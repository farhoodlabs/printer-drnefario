"""Build the standalone SolidCraft fit study from the printer's reference bodies."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
import json
import subprocess
import zipfile

import numpy as np
import trimesh as tm
from shapely.geometry import Polygon

from mount import EDGE, HERE, PI_X, SSD_X, installed, saddle

PRINTER = HERE.parents[2] / "cad/drnefario.sc"
POSE = np.array([-83., 165., -41.63])  # centre of left rail, top of flange
PI = "Pi PCB,Pi pads,Pi RJ45,Pi USB,Pi USB 2,Pi USB 3,Pi SoC,Pi ICs,Pi GPIO,Pi pins,Pi video,Pi FPC,Pi radio,Pi legend"
SSD = "SSD enclosure,SSD cover,SSD sockets,SSD contacts,SSD label,SSD text,SSD screws"
DEVICES = PI.split(",") + SSD.split(",")
STEEL = "#bbc7ce"


def run(folder, name, commands, *options):
    source = folder / (name + ".json")
    report = folder / (name + ".res")
    source.write_text(json.dumps(commands))
    subprocess.run(["solidcraft-cli", "run", source, "--results",
                    "--json-out", report, *options], cwd=folder, check=True)
    return json.loads(report.read_text())


def references(folder):
    """Use the CLI to export only the devices, without the old hardware."""
    path = folder / "parts.3mf"
    measured, _ = run(folder, "refs", [
        dict(command="inspect.measure"),
        dict(command="file.export", params=dict(path=str(path), bodies=DEVICES))
    ], "--in", PRINTER)
    with zipfile.ZipFile(path) as z:
        doc = ET.fromstring(z.read("3D/3dmodel.model"))
    colors = [e.get("displaycolor") for e in doc.findall(".//{*}base")]
    refs = {}
    for item in doc.findall(".//{*}object"):
        v = [[float(p.get(k)) for k in "xyz"] for p in item.findall(".//{*}vertex")]
        f = [[int(p.get(k)) for k in ("v1", "v2", "v3")] for p in item.findall(".//{*}triangle")]
        refs[item.get("name")] = tm.Trimesh(v, f), colors[int(item.get("pindex"))]
    assert set(refs) == set(DEVICES)
    origins = {}
    for group, key, target in (("Pi", "Pi PCB", [-6, 0, 31.5]),
                               ("SSD", "SSD enclosure", [0, 0, 13])):
        bounds = refs[key][0].bounds
        origin = bounds.mean(axis=0)
        origin[2] = bounds[0, 2]
        origins[group] = target - origin
    for name, (mesh, _) in refs.items():
        mesh.apply_translation(origins[name.split()[0]])
    return refs, measured["bodies"]


def rail():
    # Same square-corner aluminium section as the printer, clipped to length.
    half = [(0, -10.37), (15.55, -10.37), (15.55, -8.87),
            (14.5, -8.87), (14.5, -1), (17.5, -1), (17.5, 0),
            (13, 0), (13, -8.87), (0, -8.87)]
    shape = Polygon(half + [(-x, y) for x, y in reversed(half[1:-1])])
    return tm.creation.extrude_polygon(shape, 130, engine="earcut").apply_transform(
        [[1, 0, 0, 0], [0, 0, -1, 65], [0, 1, 0, 0], [0, 0, 0, 1]])


def cylinder(r, lo, hi, n=48):
    return tm.creation.cylinder(r, hi - lo, sections=n).apply_translation([0, 0, (hi + lo) / 2])


def bolt(length):
    """Button head envelope, shank diameter and socket. Bearing face at zero."""
    blank = tm.boolean.union([cylinder(1.5, -length, .1), cylinder(2.85, 0, 1.65)])
    return tm.boolean.difference([blank, cylinder(1.155, .45, 2, 6)])


def hardware():
    group = {"Rail": {"TS35 section": (rail(), "#93a0ac")}, "Pi": {}, "SSD": {}}
    part = saddle()
    nut = tm.boolean.difference([cylinder(5.5 / np.sqrt(3), -2.4, 0, 6),
                                 cylinder(1.55, -3, 1)])
    nut.apply_transform(tm.transformations.rotation_matrix(np.pi / 6, [0, 0, 1]))
    for side, name in ((-1, "Front"), (1, "Rear")):
        group[name] = {name + " saddle": (installed(part, side), "#343d48")}
        for i, (a, b) in enumerate(zip(PI_X, SSD_X), 1):
            key = f"{name} {i} "
            group["Pi"][key + "M3x10"] = (bolt(10).apply_translation([a, side * 24.5, 33.19]), STEEL)
            group[name][key + "nut"] = (nut.copy().apply_translation([a, side * 24.5, 27]), "#b1b6bf")
            screw = bolt(4).apply_transform(tm.transformations.rotation_matrix(-side * np.pi / 2, [1, 0, 0]))
            screw.apply_translation([b, side * (EDGE - 2.6), 16])
            group[name][key + "M3x4"] = (screw, STEEL)
    return group


def check(group, printer):
    """Manifold checks mesh pairs that SolidCraft's solid checker skips."""
    bodies = {n: m for parts in group.values() for n, (m, _) in parts.items()}
    assert len(bodies) == 36
    assert all(m.is_volume for m in bodies.values())
    lo, hi = np.array([m.bounds for m in bodies.values() if m is not bodies["TS35 section"]]).transpose(1, 0, 2)
    bounds = np.array([lo.min(axis=0), hi.max(axis=0)])
    np.testing.assert_allclose(bounds, [[-50.35, -39.925, -6.5], [50.1, 39.925, 48.9]], atol=.01)
    count = 0
    for (a, m), (b, n) in combinations(bodies.items(), 2):
        if (np.minimum(m.bounds[1], n.bounds[1]) - np.maximum(m.bounds[0], n.bounds[0]) <= 1e-5).any():
            continue
        count += 1
        common = tm.boolean.intersection([m, n], engine="manifold")
        assert abs(common.volume) < 1e-4, (a, b, common.volume)
    print(f"Mesh pairs with overlapping bounds checked: {count}. Stack bounds {bounds.round(3)}")
    # Straight exit space outside the reference connectors, excluding the
    # mating socket. The actual adapter and its bend radius are unknown.
    regions = {"stack": bounds, "USB and LAN": [[-90, -26, 32], [-50.5, 27, 50]],
               "SATA": [[-90, -19, 10], [-50.2, 31, 24]],
               "power": [[19, 29, 30], [31, 59, 40]]}
    for name, (lo, hi) in regions.items():
        for b in printer:
            if b["name"] in DEVICES + ["Pi carrier", "SSD side bar 1", "SSD side bar 2", "TS35 L"]:
                continue
            overlap = np.minimum(b["bbox"]["max"], hi + POSE) - np.maximum(b["bbox"]["min"], lo + POSE)
            assert min(overlap) <= .001, (name, b["name"], overlap)
    print("Other printer bodies clear at", POSE)


def write_mesh(path, parts):
    """One 3MF per component keeps the coloured reference bodies together."""
    root = ET.Element("model", unit="millimeter", xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02")
    resources = ET.SubElement(root, "resources")
    build = ET.SubElement(root, "build")
    for i, (name, (mesh, _)) in enumerate(parts.items(), 1):
        obj = ET.SubElement(resources, "object", id=str(i), name=name, type="model")
        node = ET.SubElement(obj, "mesh")
        vertices = ET.SubElement(node, "vertices")
        faces = ET.SubElement(node, "triangles")
        for x, y, z in mesh.vertices:
            ET.SubElement(vertices, "vertex", x=str(x), y=str(y), z=str(z))
        for a, b, c in mesh.faces:
            ET.SubElement(faces, "triangle", v1=str(a), v2=str(b), v3=str(c))
        ET.SubElement(build, "item", objectid=str(i))
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        with zipfile.ZipFile(path.parent / "parts.3mf") as template:
            for item in ("[Content_Types].xml", "_rels/.rels"):
                z.writestr(item, template.read(item))
        z.writestr("3D/3dmodel.model", ET.tostring(root))


def save_study(folder, group, output):
    steps = []

    def add(command, **params):
        steps.append(dict(command=command, params=params))

    add("document.metadata.set", key="description",
        value="Dr. Nefario | Pi 4 above a 7 mm SATA drive. Nominal fit study. Print the two ABS STLs.")
    add("parameters.add", name="PiLift", expression="0 mm",
        comment="0 to 35 mm. Lift Pi and screws for inspection.")
    add("parameters.add", name="Spread", expression="0 mm",
        comment="0 to 25 mm. Spread the saddles for inspection with PiLift at 35.")
    colors = defaultdict(list)
    for name, parts in group.items():
        file = folder / (name + ".3mf")
        write_mesh(file, parts)
        add("file.insert_mesh", name=name, path=file.name, crease_angle_degrees=34)
        if name in ("Front", "Rear", "Pi"):
            move = {"Front": [0, "-Spread", 0], "Rear": [0, "Spread", 0],
                    "Pi": [0, 0, "PiLift"]}[name]
            add("occurrence.move", occurrence=name + ":1", translate=move, move_grounded=True, capture=True)
        for body, (_, color) in parts.items():
            colors[color].append(body)
    for color, bodies in colors.items():
        add("appearance.assign", bodies=bodies, color=color)
    for name, yaw, pitch, distance in [("Port side", 1.03, .38, 210), ("Clips", -.6, -.44, 221),
                                       ("Rail end", 0, .15, 201), ("Board", 0, 1.57, 237),
                                       ("Separated", .89, .48, 263)]:
        camera = dict(target=[0, 0, 30 if name == "Separated" else 16],
                      yaw=yaw, pitch=pitch, distance=distance, fov=.67)
        add("view.save", name=name, camera=camera)
        if name == "Port side":
            add("view.set_home", camera=camera)
    # Check both ends of each assembly parameter, including the return trip.
    for key, value in [("PiLift", 35), ("Spread", 25), ("Spread", 0), ("PiLift", 0)]:
        add("parameters.change", name=key, expression=f"{value} mm")
        add("inspect.measure")
    add("inspect.interference")
    report = run(folder, "study", steps, "--save", output)
    assert report[-1]["count"] == 0
    states = [r for r in report if "body_count" in r and "bodies" in r]
    assert len(states) == 4
    for state, (lift, spread) in zip(states, [(35, 0), (35, 25), (35, 0), (0, 0)]):
        offsets = {"Pi": [0, 0, lift], "Front": [0, -spread, 0], "Rear": [0, spread, 0]}
        expected = {n: m.bounds + offsets.get(key, [0, 0, 0])
                    for key, parts in group.items() for n, (m, _) in parts.items()}
        assert len(state["bodies"]) == len(expected)
        for body in state["bodies"]:
            assert body["closed"]
            actual = [body["bbox"][k] for k in ("min", "max")]
            np.testing.assert_allclose(actual, expected[body["name"]], atol=.002)
    print("SolidCraft bodies", report[-2]["body_count"], "unchecked", len(report[-1].get("unchecked", [])))


if __name__ == "__main__":
    with TemporaryDirectory() as scratch:
        folder = Path(scratch)
        devices, measured = references(folder)
        groups = hardware()
        for name, data in devices.items():
            groups[name.split()[0]][name] = data
        check(groups, measured)
        save_study(folder, groups, HERE / "pi-ssd-din.sc")

"""Fetch the crystals of the data set distances and compute the distances round the metal.

Records of the Crystallography Open Database, each a molecule with a metal between two flat rings. The metal stands on a point through
which the molecule is turned over, so one ring is in the file and the second follows from the first. A warm crystal can have a ring at
two sites: then the file has both, each with its share.

usage:
  python3 -I fetch.py DIR       download the records to DIR, compute, compare with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the files of extract/ that come from the records
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-28. The file sandwiches.csv was typed from the sources that it names, and no program writes it.
"""

import csv
import hashlib
import math
import os
import re
import sys
import time
import urllib.request

URL = "https://www.crystallography.net/cod/{}.cif"
HERE = os.path.dirname(os.path.abspath(__file__))
# record, metal, atoms of one ring
RECORDS = (
    ("2101468", "V", 5),
    ("1505734", "Cr", 6),
    ("7033930", "Fe", 5),
    ("7033932", "Fe", 5),
    ("7033933", "Ni", 5),
)

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def plain(word):
    return float(re.sub(r"\(\d+\)", "", word))


def dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


def cross(p, q):
    return (
        p[1] * q[2] - p[2] * q[1],
        p[2] * q[0] - p[0] * q[2],
        p[0] * q[1] - p[1] * q[0],
    )


def unit(p):
    n = math.sqrt(dot(p, p))
    return tuple(a / n for a in p)


def moved(term, place):
    """One coordinate of a move of the file, as -x+1/2, at the place (x, y, z)."""
    total = 0.0
    for sign, part in re.findall(r"([+-]?)([xyz]|\d+/\d+|\d+)", term.replace(" ", "")):
        s = -1 if sign == "-" else 1
        if part in "xyz":
            total += s * place["xyz".index(part)]
        else:
            top, _, low = part.partition("/")
            total += s * float(top) / float(low or 1)
    return total


def take(path):
    """What one record has: the cell, the temperature, the moves and the atoms as (label, kind, place, share, site)."""
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    find = lambda key: re.search(re.escape(key) + r"\s+(\S+)", text).group(1)
    cell = [
        plain(find("_cell_" + k))
        for k in (
            "length_a",
            "length_b",
            "length_c",
            "angle_alpha",
            "angle_beta",
            "angle_gamma",
        )
    ]
    moves = re.findall(
        r"^(?:\d+ )?'?([-+xyz\d/ ]+,[-+xyz\d/ ]+,[-+xyz\d/ ]+)'?$", text, re.MULTILINE
    )
    names = re.search(r"((?:_atom_site_(?!aniso)\w+\n)+)", text)
    keys = names.group(1).split()
    rows = []
    for line in text[names.end() :].split("\n"):
        part = line.split()
        if len(part) != len(keys):
            break
        rows.append(dict(zip(keys, part, strict=True)))
    group = "_atom_site_disorder_group"
    kind = lambda r: (
        r.get("_atom_site_type_symbol")
        or re.match("[A-Z][a-z]?", r["_atom_site_label"]).group(0)
    )
    atoms = [
        (
            r["_atom_site_label"],
            kind(r),
            tuple(plain(r["_atom_site_fract_" + k]) for k in "xyz"),
            plain(r.get("_atom_site_occupancy", "1")),
            r.get(group, "1").replace(".", "1"),
        )
        for r in rows
    ]
    warm = re.search(
        r"_(?:diffrn_ambient|cell_measurement)_temperature\s+(\d\S*)", text
    )
    return cell, plain(warm.group(1)), moves, atoms


def straight(cell, p):
    """A place in the cell as (x, y, z) in angstroms."""
    a, b, c = cell[:3]
    al, be, ga = (math.radians(w) for w in cell[3:])
    x, y, z = p
    cy = (math.cos(al) - math.cos(be) * math.cos(ga)) / math.sin(ga)
    return (
        a * x + b * y * math.cos(ga) + c * z * math.cos(be),
        b * y * math.sin(ga) + c * z * cy,
        c * z * math.sqrt(1 - math.cos(be) ** 2 - cy**2),
    )


def rings(record, metal, n, path):
    """The sites of one ring round the metal: the share and the places of its n carbon atoms from the metal, in the order of the ring."""
    cell, kelvin, moves, atoms = take(path)
    centre = next(p for _, kind, p, _, _ in atoms if kind == metal)
    out = []
    for site in sorted({a[4] for a in atoms if a[1] == "C"}):
        found = {}
        for _, kind, p, share, s in atoms:
            if kind != "C" or s != site:
                continue
            for move in moves:
                q = [moved(t, p) for t in move.split(",")]
                q = tuple(a - b - round(a - b) for a, b in zip(q, centre, strict=True))
                w = straight(cell, q)
                if math.sqrt(dot(w, w)) < 2.6:
                    found[tuple(round(u, 4) for u in w)] = share
        places = sorted(found, key=lambda w: math.sqrt(dot(w, w)))
        first = places[0]
        ring = [first]
        while len(ring) < n:
            rest = [w for w in places if w not in ring]
            ring.append(min(rest, key=lambda w: math.dist(w, ring[-1])))
        out.append((site, found[first], ring))
    return kelvin, out


def frame(ring):
    """The mean plane of the ring as three directions, z from the metal to the ring."""
    mid = tuple(sum(w[k] for w in ring) / len(ring) for k in range(3))
    normal = (0.0, 0.0, 0.0)
    for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
        c = cross(
            tuple(a - b for a, b in zip(p, mid, strict=True)),
            tuple(a - b for a, b in zip(q, mid, strict=True)),
        )
        normal = tuple(a + b for a, b in zip(normal, c, strict=True))
    z = unit(normal)
    if dot(z, mid) < 0:
        z = tuple(-a for a in z)
    x = unit(
        tuple(
            a - b - dot(tuple(c - d for c, d in zip(ring[0], mid, strict=True)), z) * k
            for a, b, k in zip(ring[0], mid, z, strict=True)
        )
    )
    return x, cross(z, x), z


def compute(folder):
    atoms, lines = (
        ["record,site,atom,x,y,z"],
        [
            (
                "record,metal,temperature_K,site,share,metal_carbon_low,metal_carbon_high,metal_carbon_mean,"
                "carbon_carbon_low,carbon_carbon_high,metal_to_ring"
            )
        ],
    )
    for record, metal, n in RECORDS:
        kelvin, sites = rings(record, metal, n, os.path.join(folder, record + ".cif"))
        x, y, z = frame(max(sites, key=lambda s: s[1])[2])
        for site, share, ring in sites:
            far = [100 * math.sqrt(dot(w, w)) for w in ring]
            side = [
                100 * math.dist(p, q)
                for p, q in zip(ring, ring[1:] + ring[:1], strict=True)
            ]
            own = frame(ring)[2]
            high = 100 * sum(dot(w, own) for w in ring) / n
            lines.append(
                f"{record},{metal},{kelvin:g},{site},{share:g},{min(far):.1f},{max(far):.1f},{sum(far) / n:.1f},{min(side):.1f},{max(side):.1f},{high:.1f}"
            )
            atoms += [
                f"{record},{site},C{k + 1},{100 * dot(w, x):.1f},{100 * dot(w, y):.1f},{100 * dot(w, z):.1f}"
                for k, w in enumerate(ring)
            ]
    return {
        "crystals.csv": "\n".join(lines) + "\n",
        "atoms.csv": "\n".join(atoms) + "\n",
    }


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    atoms = table("atoms.csv")
    for r in table("crystals.csv"):
        far = [
            math.hypot(float(a["x"]), float(a["y"]), float(a["z"]))
            for a in atoms
            if (a["record"], a["site"]) == (r["record"], r["site"])
        ]
        if (
            abs(sum(far) / len(far) - float(r["metal_carbon_mean"])) > 0.1
            or abs(min(far) - float(r["metal_carbon_low"])) > 0.15
        ):
            fault(
                f"record {r['record']}, site {r['site']}: the distances do not follow from the places of the atoms"
            )
    outer = {"V": 5, "Fe": 8, "Co": 9, "Ni": 10, "Ru": 8, "Cr": 6}
    for r in table("sandwiches.csv"):
        ring = 5 if r["ring"] == "C5H5" else 6
        if outer[r["metal"]] + 2 * ring != int(r["count"]):
            fault(f"{r['name']}: the count is not {outer[r['metal']]} + {2 * ring}")
    print(
        f"{len(atoms)} places in {len(table('crystals.csv'))} rings, {len(table('sandwiches.csv'))} sandwiches"
    )


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for record, _, _ in RECORDS:
        path = os.path.join(folder, record + ".cif")
        for _ in range(5):
            if os.path.exists(path):
                break
            try:
                with urllib.request.urlopen(
                    urllib.request.Request(
                        URL.format(record),
                        headers={"User-Agent": "handbook-data-fetch"},
                    ),
                    timeout=60,
                ) as r:
                    got = r.read()
                with open(path, "wb") as f:
                    f.write(got)
            except OSError as e:
                print(f"note: {record} did not answer: {e}")
                time.sleep(5)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(record + ".cif"):
                print(
                    f"note: {record} is not the file of 2026-12-28; the numbers count"
                )
    for name, text in compute(folder).items():
        path = os.path.join(HERE, "extract", name)
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name} is not what the records have")


def main(args):
    write = args[:1] == ["--write"]
    args = args[write:]
    if len(args) != 1:
        sys.exit(__doc__)
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    sys.exit(1 if faults else 0)


if __name__ == "__main__":
    main(sys.argv[1:])

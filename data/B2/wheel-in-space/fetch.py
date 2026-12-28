"""ATP synthase of cattle from the Protein Data Bank (entries 5ARA and 2XND): make the tables of extract/ and measure what the book uses.

usage:
  python3 -I fetch.py DIR           download the entries to DIR, make the tables again and compare them with those of extract/
  python3 -I fetch.py --write DIR   the same, and write the tables
  python3 -I fetch.py --check       check the numbers only, without the network
"""

import csv
import io
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/pdbe/entry-files/download/"
HEAD = ("part", "chain", "place", "unit", "x", "y", "z")
RING = "JKLMNOPQ"
PARTS = {**dict.fromkeys("ABC", "alpha"), **dict.fromkeys("DEF", "beta"), "G": "gamma", "H": "delta", "I": "epsilon", **dict.fromkeys(RING, "c"),
         "S": "OSCP", "T": "b", "U": "d", "V": "F6", "W": "a"}
KEY = 58                                                      # the glutamate of each tooth that carries H+

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(path):
    """The alpha carbons of an entry as text."""
    names, text = [], io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    out.writerow(HEAD)
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.strip().split(".")[1])
            elif line.startswith("ATOM"):
                a = dict(zip(names, line.split()))
                if a["label_atom_id"] == "CA" and a["label_alt_id"] in (".", "A"):
                    c = a["auth_asym_id"]
                    out.writerow((PARTS[c], c, a["auth_seq_id"], a["auth_comp_id"], a["Cartn_x"], a["Cartn_y"], a["Cartn_z"]))
    return text.getvalue()


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [(r["part"], r["chain"], int(r["place"]), r["unit"], tuple(float(r[k]) for k in "xyz")) for r in csv.DictReader(f)]


def mean(points):
    return tuple(sum(v) / len(points) for v in zip(*points))


def frame(rows):
    """The middle of the ring, and its axis as a unit vector that points to the head."""
    teeth = {c: [r[4] for r in rows if r[1] == c] for c in RING}
    mid = {c: mean(p) for c, p in teeth.items()}
    centre = mean(list(mid.values()))
    order = [RING[0]]
    while len(order) < 8:
        order.append(min((c for c in RING if c not in order), key=lambda c: math.dist(mid[c], mid[order[-1]])))
    n = [0.0, 0.0, 0.0]
    for a, b in zip(order, order[1:] + order[:1]):
        u, v = ([p - q for p, q in zip(mid[c], centre)] for c in (a, b))
        n = [n[0] + u[1] * v[2] - u[2] * v[1], n[1] + u[2] * v[0] - u[0] * v[2], n[2] + u[0] * v[1] - u[1] * v[0]]
    size = math.hypot(*n)
    n = [k / size for k in n]
    head = mean([r[4] for r in rows if r[0] in ("alpha", "beta")])
    if sum((p - q) * k for p, q, k in zip(head, centre, n)) < 0:
        n = [-k for k in n]
    return centre, n


def along(p, centre, n):
    """Height along the axis, and the distance from it."""
    d = [a - b for a, b in zip(p, centre)]
    z = sum(a * b for a, b in zip(d, n))
    return z, math.sqrt(max(0.0, sum(a * a for a in d) - z * z))


def inside(words, got, low, high):
    print(f"{words}: {got:.1f}")
    if not low <= got <= high:
        fault(f"the book says between {low} and {high}")


def check():
    for name, count in (("machine-5ara", 4638), ("motor-2xnd", 3892)):
        rows = read(name)
        if len(rows) != count or {r[1] for r in rows if r[0] == "c"} != set(RING):
            fault(f"{name} must have {count} rows and eight teeth")
        centre, n = frame(rows)
        for r in rows:
            if r[0] == "c" and r[2] == KEY:
                if r[3] != "GLU":
                    fault(f"place {KEY} of chain {r[1]} is not a glutamate")
                z, far = along(r[4], centre, n)
                inside(f"{name}, tooth {r[1]}: height of the key place in the ring, in angstrom", z, -1, 1.5)
                inside(f"{name}, tooth {r[1]}: distance from the axis", far, 16, 17)
        z = [along(r[4], centre, n)[0] for r in rows]
        inside(f"{name}: whole height", max(z) - min(z), 205, 215)
        head = along(mean([r[4] for r in rows if r[0] in ("alpha", "beta")]), centre, n)[0]
        inside(f"{name}: from the middle of the ring to the middle of the head", head, 114, 120)


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        for name in ("machine-5ara", "motor-2xnd"):
            entry = name.split("-")[1]
            path = os.path.join(args[0], entry + ".cif")
            if not os.path.exists(path):
                request = urllib.request.Request(URL + entry + ".cif", headers={"User-Agent": "textbook-check/1.0"})
                with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                    f.write(r.read())
            text, mine = table(path), os.path.join(HERE, "extract", name + ".csv")
            if write:
                with open(mine, "w", encoding="utf-8", newline="") as f:
                    f.write(text)
            with open(mine, encoding="utf-8", newline="") as f:
                if f.read() != text:
                    fault(f"{name} is not what the entry gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

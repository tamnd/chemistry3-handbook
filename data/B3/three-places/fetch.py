"""Three transfer RNAs and a message in the ribosome, and who stands near the new bond, from the entry 4Y4P.

usage:
  python3 -I fetch.py --check   check the tables, without the network
  python3 -I fetch.py FOLDER    get the entry into FOLDER, check its sum, and compute the tables again
"""

import csv
import gzip
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "4Y4P.cif.gz"
URL = "https://files.rcsb.org/download/" + NAME
PARTS = {"1v": "message", "1w": "A", "1x": "P", "1y": "E"}
FRAME = {"1A": "large", "1a": "small"}             # the two long RNA chains
RNA = {"1", "2", "32"}                              # numbers of the ribosomal RNA chains in the entry
MAIN = {"N", "CA", "C", "O", "OXT"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def atoms(path):
    """All atoms of the first ribosome that belong to a chain and are not hydrogen, with all names for the proteins."""
    names, out, title, seen = [], [], {}, set()
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.strip().split(".")[1])
            elif names and line.startswith(("ATOM", "HETATM")):
                r = dict(zip(names, line.split()))
                chain, kind = r["auth_asym_id"], r["label_entity_id"]
                if len(chain) != 2 or chain[0] != "1" or int(kind) > 55 or r["type_symbol"] == "H":
                    continue
                key = (chain, r["auth_seq_id"], r["pdbx_PDB_ins_code"], r["label_atom_id"].strip('"'))
                if key in seen:
                    continue
                seen.add(key)
                out.append((chain, kind, int(r["auth_seq_id"]), r["label_comp_id"], key[3], tuple(float(r["Cartn_" + k]) for k in "xyz")))
            elif not names and "50S ribosomal protein" in line:
                w = line.split("'")
                title[w[0].split()[0]] = w[1].split()[-1]
    return out, title


def minus(a, b):
    return tuple(i - j for i, j in zip(a, b))


def dot(a, b):
    return sum(i * j for i, j in zip(a, b))


def unit(a):
    n = math.sqrt(dot(a, a))
    return tuple(i / n for i in a)


def middle(points):
    points = list(points)
    return tuple(sum(p[k] for p in points) / len(points) for k in range(3))


def tables(path):
    every, title = atoms(path)
    at = {(a[0], a[2], a[4]): a[5] for a in every}
    bond = middle((at["1w", 76, "O3'"], at["1x", 76, "O3'"]))
    word = middle((at["1v", 17, "C1'"], at["1v", 20, "C1'"]))
    up = unit(minus(bond, word))
    along = minus(at["1v", 20, "C1'"], at["1v", 14, "C1'"])
    right = unit(tuple(i - dot(along, up) * j for i, j in zip(along, up)))
    front = (right[1] * up[2] - right[2] * up[1], right[2] * up[0] - right[0] * up[2], right[0] * up[1] - right[1] * up[0])

    def turn(p):
        d = minus(p, word)
        return [f"{dot(d, axis):.1f}" for axis in (right, up, front)]

    places = []
    count = {}
    for chain, _, number, name, atom, p in every:
        if chain in PARTS and (atom == "P" or (chain == "1v" and atom == "C1'") or (chain != "1v" and number == 76 and atom == "O3'") or (chain != "1v" and number in (34, 35, 36) and atom == "C1'")):
            places.append([PARTS[chain], number, name, atom, *turn(p)])
        elif chain in FRAME and atom == "P":
            count[chain] = count.get(chain, 0) + 1
            if count[chain] % 12 == 0:
                places.append([FRAME[chain], number, name, atom, *turn(p)])
    shells = [[5 * k, 5 * k + 5, 0, 0] for k in range(16)]
    near = {}
    for chain, kind, number, name, atom, p in every:
        if chain in PARTS:
            continue
        d = math.dist(p, bond)
        if d < 80:
            shells[int(d // 5)][2 if kind in RNA else 3] += 1
        if kind not in RNA:
            side = atom not in MAIN
            best = near.setdefault((chain, kind), [None, None])
            if best[0] is None or d < best[0][0]:
                best[0] = (d, number, name)
            if side and (best[1] is None or d < best[1][0]):
                best[1] = (d, number, name)
    nearest = [[title[kind], f"{b[0][0]:.1f}", f"{b[0][2]} {b[0][1]}", f"{b[1][0]:.1f}", f"{b[1][2]} {b[1][1]}"] for (_, kind), b in sorted(near.items(), key=lambda n: n[1][0][0])[:8]]
    return {"places.csv": (["part", "number", "unit", "atom", "x_A", "y_A", "z_A"], places),
            "shells.csv": (["from_A", "to_A", "rna_atoms", "protein_atoms"], shells),
            "nearest-proteins.csv": (["protein", "nearest_atom_A", "its_unit", "nearest_side_chain_atom_A", "its_unit_side"], nearest)}


def check():
    places = {(r["part"], int(r["number"]), r["atom"]): tuple(float(r[a + "_A"]) for a in "xyz") for r in read("places.csv")}
    shells = read("shells.csv")
    near = read("nearest-proteins.csv")
    ends = {p: places[p, 76, "O3'"] for p in "APE"}
    way = {p: math.dist(places[p, 35, "C1'"], ends[p]) / 10 for p in "APE"}
    step = [math.dist(places["message", a, "P"], places["message", b, "P"]) / 10 for a, b in ((13, 16), (16, 19), (19, 22))]
    inside = [sum(int(r[k]) for r in shells if int(r["to_A"]) <= 20) for k in ("rna_atoms", "protein_atoms")]
    print(f"from the word to the load: A {way['A']:.1f}, P {way['P']:.1f}, E {way['E']:.1f} nm")
    print(f"between the ends: A to P {math.dist(ends['A'], ends['P']):.1f}, P to E {math.dist(ends['P'], ends['E']):.1f} angstrom")
    print("three letters of the message: " + ", ".join(f"{s:.1f}" for s in step) + " nm")
    print(f"within 20 angstrom of the place of the bond: {inside[0]} atoms of RNA and {inside[1]} of protein")
    print("nearest proteins: " + "; ".join(f"{r['protein']} {r['nearest_atom_A']} (side chain {r['nearest_side_chain_atom_A']})" for r in near[:4]))
    if inside != [1212, 48] or near[0]["protein"] != "L27" or not 5 < math.dist(ends["A"], ends["P"]) < 6.5:
        fault("the tables do not have the numbers of the chapter")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
            f.write(page.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want.get(NAME):
            fault(NAME + " is not the file that we read")
    for name, (head, rows) in tables(path).items():
        target = os.path.join(out, name)
        with open(target, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([head, *rows])
        with open(target, encoding="utf-8") as a:
            text = a.read()
        here = os.path.join(HERE, "extract", name)
        if not os.path.exists(here):
            fault("there is no table " + name)
            continue
        with open(here, encoding="utf-8") as b:
            if text != b.read():
                fault(name + " differs from the table of the book")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)

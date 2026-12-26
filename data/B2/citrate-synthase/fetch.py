"""Fetch the source of the data set citrate-synthase and check the numbers.

Two entries of the Protein Data Bank: 1CTS, citrate synthase from the heart of a pig with citrate, open, and 2CTS, the same with
citrate and coenzyme A, closed. S. Remington, G. Wiegand and R. Huber, J. Mol. Biol. 158, 111-152 (1982),
doi:10.1016/0022-2836(82)90452-1. The files of the archive have the licence CC0 1.0.

usage:
  python3 -I fetch.py DIR           download the entries to DIR, take the atoms, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

Date of the first download: 2026-12-25.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://files.rcsb.org/view/"
ENTRIES = ("1CTS", "2CTS")
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("chain.csv", "pocket.csv")
HEAD = "entry,residue,number,atom,element,x,y,z"
# residues with an atom within 4 angstrom of the citrate in one of the two entries
POCKET = (238, 242, 274, 275, 320, 329, 373, 375, 397, 401)
TOUCH = {"1CTS": [238, 242, 274, 401], "2CTS": list(POCKET)}
TURNS = (276, 378)

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, by):
    if abs(got - want) > by:
        fault(f"{what}: {got:.3f}, want {want}")


def take(folder):
    """The two files as text."""
    out = {name: [HEAD] for name in FILES}
    for entry in ENTRIES:
        with open(os.path.join(folder, entry + ".pdb"), encoding="ascii") as f:
            for line in f:
                kind = line[:6].strip()
                if kind not in ("ATOM", "HETATM"):
                    continue
                atom, residue, number = line[12:16].strip(), line[17:20].strip(), int(line[22:26])
                element = line[76:78].strip().capitalize()
                row = ",".join([entry, residue, str(number), atom, element, *(line[a:a + 8].strip() for a in (30, 38, 46))])
                if kind == "ATOM" and atom == "CA":
                    out["chain.csv"].append(row)
                if (kind == "ATOM" and number in POCKET) or residue in ("CIT", "COA"):
                    out["pocket.csv"].append(row)
    return {name: "\n".join(rows) + "\n" for name, rows in out.items()}


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return [(r["entry"], r["residue"], int(r["number"]), r["atom"], tuple(float(r[k]) for k in "xyz")) for r in csv.DictReader(f)]


def middle(points):
    return tuple(sum(p[k] for p in points) / len(points) for k in range(3))


def fit(p, q):
    """The turn and the shift that lay p on q (least squares), after Horn: the best quaternion by powers of a 4 x 4 matrix."""
    a, b = middle(p), middle(q)
    s = [[sum((u[i] - a[i]) * (v[j] - b[j]) for u, v in zip(p, q, strict=True)) for j in range(3)] for i in range(3)]
    n = [[s[0][0] + s[1][1] + s[2][2], s[1][2] - s[2][1], s[2][0] - s[0][2], s[0][1] - s[1][0]],
         [0, s[0][0] - s[1][1] - s[2][2], s[0][1] + s[1][0], s[2][0] + s[0][2]],
         [0, 0, -s[0][0] + s[1][1] - s[2][2], s[1][2] + s[2][1]], [0, 0, 0, -s[0][0] - s[1][1] + s[2][2]]]
    for i in range(4):
        for j in range(i):
            n[i][j] = n[j][i]
    shift = max(sum(abs(x) for x in row) for row in n)
    w = [1.0, 0.1, 0.1, 0.1]
    for _ in range(4000):
        w = [sum(n[i][j] * w[j] for j in range(4)) + shift * w[i] for i in range(4)]
        size = math.sqrt(sum(x * x for x in w))
        w = [x / size for x in w]
    e, x, y, z = w
    turn = ((e * e + x * x - y * y - z * z, 2 * (x * y - e * z), 2 * (x * z + e * y)),
            (2 * (x * y + e * z), e * e - x * x + y * y - z * z, 2 * (y * z - e * x)),
            (2 * (x * z - e * y), 2 * (y * z + e * x), e * e - x * x - y * y + z * z))
    move = tuple(b[i] - sum(turn[i][j] * a[j] for j in range(3)) for i in range(3))
    return turn, move, math.degrees(2 * math.acos(min(1.0, abs(e))))


def lay(turn, move, p):
    return tuple(sum(turn[i][j] * p[j] for j in range(3)) + move[i] for i in range(3))


def rms(p, q):
    return math.sqrt(sum(math.dist(u, v) ** 2 for u, v in zip(p, q, strict=True)) / len(p))


def on_the_core(p, q):
    """Lay p on q again and again with the pairs that are less than 1 angstrom apart."""
    use = list(p)
    for _ in range(60):
        turn, move, _ = fit([p[i] for i in use], [q[i] for i in use])
        laid = {i: lay(turn, move, p[i]) for i in p}
        new = [i for i in p if math.dist(laid[i], q[i]) < 1.0]
        if new == use:
            break
        use = new
    return laid, use


def check():
    chain = {e: {n: p for entry, _, n, _, p in read("chain.csv") if entry == e} for e in ENTRIES}
    a, b = chain["1CTS"], chain["2CTS"]
    if sorted(a) != list(range(1, 438)) or sorted(b) != list(range(1, 438)):
        fault("the chain does not have the residues 1 to 437")
    turn, move, _ = fit(list(a.values()), list(b.values()))
    near("all residues", rms([lay(turn, move, p) for p in a.values()], list(b.values())), 2.40, 0.01)
    laid, core = on_the_core(a, b)
    if len(core) != 292:
        fault(f"the core has {len(core)} residues, want 292")
    near("the core", rms([laid[i] for i in core], [b[i] for i in core]), 0.51, 0.01)
    part = range(TURNS[0], TURNS[1] + 1)
    _, _, angle = fit([laid[i] for i in part], [b[i] for i in part])
    near("the turn of the small part, degrees", angle, 18.6, 0.1)
    far = max(part, key=lambda i: math.dist(laid[i], b[i]))
    if far != 311:
        fault(f"residue {far} moves furthest, want 311")
    near("the furthest move", math.dist(laid[far], b[far]), 12.5, 0.1)
    pocket = read("pocket.csv")
    for entry, want in TOUCH.items():
        citrate = [p for e, r, _, _, p in pocket if e == entry and r == "CIT"]
        got = sorted({n for e, r, n, _, p in pocket if e == entry and r not in ("CIT", "COA") and min(math.dist(p, c) for c in citrate) < 4})
        if got != want:
            fault(f"{entry}: the residues {got} touch the citrate, want {want}")
    sulfur = next(p for e, r, _, atom, p in pocket if e == "2CTS" and r == "COA" and atom == "S1P")
    near("sulfur to citrate", min(math.dist(sulfur, p) for e, r, _, _, p in pocket if e == "2CTS" and r == "CIT"), 10.7, 0.06)
    print("437 residues in two shapes, the core, the turn, the furthest move and the two pockets: " + ("good" if not faults else "not good"))


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for entry in ENTRIES:
        path = os.path.join(out, entry + ".pdb")
        if not os.path.exists(path):
            request = urllib.request.Request(URL + entry + ".pdb", headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        if got != want.get(entry + ".pdb"):
            print(f"note: {entry}.pdb is not the file of 2026-12-25; the atoms count")
    for name, text in take(out).items():
        if write:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name} is not what the entries have")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

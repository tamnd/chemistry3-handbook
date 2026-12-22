"""Fetch the source of the data set catalase-1dgb and check the numbers.

Protein Data Bank entry 1DGB, human erythrocyte catalase at 2.2 angstrom, from C. D. Putnam, A. S. Arvai, Y. Bourne and
J. A. Tainer, J. Mol. Biol. 296, 295-309 (2000), doi:10.1006/jmbi.1999.3458. The files of the archive have the licence CC0 1.0.

usage:
  python3 -I fetch.py DIR       download the entry to DIR, take the atoms, compare them with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

Date of the first download: 2026-12-22.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://files.rcsb.org/download/1DGB.pdb"
ENTRY = "1DGB.pdb"
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("chain.csv", "pocket.csv")
HEAD = "residue,number,atom,element,x,y,z"
POCKET = {("HEM", 1200), ("TYR", 358), ("HIS", 75), ("ASN", 148)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def take(path):
    """The two files as text: the alpha carbon atoms of chain A, and all atoms of the heme and of three side chains."""
    out = {name: [HEAD] for name in FILES}
    with open(path, encoding="ascii") as f:
        for line in f:
            if line[:6] not in ("ATOM  ", "HETATM") or line[21] != "A" or line[16] not in " A":
                continue
            residue, number, atom = line[17:20].strip(), int(line[22:26]), line[12:16].strip()
            row = ",".join([residue, str(number), atom, line[76:78].strip().capitalize(), *(line[a:a + 8].strip() for a in (30, 38, 46))])
            if line.startswith("ATOM") and atom == "CA":
                out["chain.csv"].append(row)
            if (residue, number) in POCKET:
                out["pocket.csv"].append(row)
    return {name: "\n".join(rows) + "\n" for name, rows in out.items()}


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return [(r["residue"], int(r["number"]), r["atom"], tuple(float(r[k]) for k in "xyz")) for r in csv.DictReader(f)]


def check():
    chain, pocket = read("chain.csv"), read("pocket.csv")
    steps = [math.dist(a[3], b[3]) for a, b in zip(chain, chain[1:], strict=False) if b[1] == a[1] + 1]
    if len(chain) != 498 or len(steps) != 497:
        fault(f"{len(chain)} links and {len(steps)} steps, want 498 and 497")
    # neighbours in a protein chain are 3.8 angstrom apart, or 2.9 where the link has the cis form, which is rare
    if any(abs(d - 3.8) > 0.2 for d in steps if abs(d - 2.9) > 0.2) or sum(d < 3.2 for d in steps) > 3:
        fault("two neighbours of the chain are not 3.8 angstrom apart")
    at = {(r, n, a): p for r, n, a, p in pocket}
    iron = at["HEM", 1200, "FE"]
    ring = [math.dist(iron, at["HEM", 1200, a]) for a in ("NA", "NB", "NC", "ND")]
    below = math.dist(iron, at["TYR", 358, "OH"])
    if any(abs(d - 1.95) > 0.15 for d in ring) or abs(below - 1.74) > 0.005:
        fault("the iron has other neighbours than in the entry")
    print(f"{len(chain)} links; iron to nitrogen {min(ring):.2f} to {max(ring):.2f} angstrom, iron to the oxygen of Tyr 358 {below:.2f}")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, ENTRY)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want.get(ENTRY):
        print("note: the entry is not the file of 2026-12-22; the atoms count")
    for name, text in take(path).items():
        if write:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{name} is not what the entry has")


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

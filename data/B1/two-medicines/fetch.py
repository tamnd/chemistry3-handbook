"""Fetch the source of the data set two-medicines and check the numbers.

Two entries of the Protein Data Bank: 5F19, a human cyclooxygenase with the acetyl group of aspirin on serine 530, at 2.04 angstrom, from
M. J. Lucido, B. J. Orlando, A. J. Vecchio and M. G. Malkowski, Biochemistry 55, 1226-1238 (2016), doi:10.1021/acs.biochem.5b01378; and
1HWK, a part of human HMG-CoA reductase with a statin, at 2.22 angstrom, from E. S. Istvan and J. Deisenhofer, Science 292, 1160-1164
(2001), doi:10.1126/science.1059344. The files of the archive have the licence CC0 1.0.

usage:
  python3 -I fetch.py DIR           download the entries to DIR, take the atoms, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://files.rcsb.org/view/"
ENTRIES = ("1HWK", "5F19")
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"5F19": "serine-530.csv", "1HWK": "statin-seat.csv"}
HEAD = "entry,chain,residue,number,atom,element,x,y,z"
# whole residues, taken from the file: the serine with the acetyl group and its neighbours; the statin of chain A and what it touches
KEEP = {("5F19", "A"): (205, 344, 348, 349, 381, 385, 530),
        ("1HWK", "A"): (590, 684, 690, 691), ("1HWK", "B"): (559, 565, 735, 755)}
GUEST = "117"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def atoms(path):
    """The atoms of an entry in the order of the file. Of two places for one atom the one with the higher share, or the first."""
    rows, share = {}, {}
    with open(path, encoding="ascii") as f:
        for line in f:
            if line[:6] not in ("ATOM  ", "HETATM"):
                continue
            key = (line[21], int(line[22:26]), line[17:20].strip(), line[12:16].strip())
            part = float(line[54:60])
            if key not in share or part > share[key]:
                share[key] = part
                rows[key] = (line[76:78].strip().capitalize(), *(line[a:a + 8].strip() for a in (30, 38, 46)))
    return rows


def take(folder):
    """The two files as text."""
    out = {name: [HEAD] for name in FILES.values()}
    for entry in ENTRIES:
        for (chain, number, residue, atom), rest in atoms(os.path.join(folder, entry + ".pdb")).items():
            if (residue == GUEST and chain == "A") or (residue != "HOH" and number in KEEP.get((entry, chain), ())):
                out[FILES[entry]].append(",".join([entry, chain, residue, str(number), atom, *rest]))
    return {name: "\n".join(rows) + "\n" for name, rows in out.items()}


def read(name):
    """The places as {(residue, chain, number, atom): (x, y, z)}."""
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return {(r["residue"], r["chain"], int(r["number"]), r["atom"]): tuple(float(r[k]) for k in "xyz") for r in csv.DictReader(f)}


# from the end of the acetyl group to its neighbours, angstrom
ACETYL = [(("TYR", 385, "OH"), "OAC", 3.08), (("VAL", 344, None), "C2A", 3.56), (("PHE", 205, None), "C2A", 3.87),
          (("TYR", 348, None), "C2A", 3.93), (("VAL", 349, None), "C2A", 4.08), (("PHE", 381, None), "OAC", 3.78)]
# from the statin to the protein, angstrom
STATIN = [("SER", "A", 684, "OG", "O1A", 2.65), ("LYS", "B", 735, "NZ", "O1B", 2.76), ("ASP", "A", 690, "OD2", "O3", 2.79),
          ("ARG", "A", 590, "NH1", "O3", 3.03), ("LYS", "A", 691, "NZ", "O5", 2.84), ("GLU", "B", 559, "OE2", "O5", 2.69),
          ("ASN", "B", 755, "ND2", "O5", 3.02), ("SER", "B", 565, "OG", "O18", 2.86)]
# bonds of the acetyl group and of the part that copies the substrate, angstrom, with how far they may be from the usual length
BONDS = [("OG", "C1A", 1.34), ("C1A", "OAC", 1.21), ("C1A", "C2A", 1.50)]
COPY = [("C1", "O1A", 1.25), ("C1", "O1B", 1.25), ("C1", "C2", 1.52), ("C2", "C3", 1.52), ("C3", "O3", 1.43), ("C3", "C4", 1.52),
        ("C4", "C5", 1.52), ("C5", "O5", 1.43), ("C5", "C6", 1.52), ("C6", "C7", 1.52)]


def near(what, got, want, by):
    if abs(got - want) > by:
        fault(f"{what}: {got:.3f}, want {want}")


def check():
    first, second = read("serine-530.csv"), read("statin-seat.csv")
    end = {a: p for (_, _, n, a), p in first.items() if n == 530}
    guest = {a: p for (r, _, _, a), p in second.items() if r == GUEST}
    if len(end) != 9 or len(guest) != 41:
        fault(f"{len(end)} atoms in residue 530, want 9; {len(guest)} in the statin, want 41")
    for (residue, number, atom), own, want in ACETYL:
        places = [p for (r, _, n, a), p in first.items() if (r, n) == (residue, number) and atom in (None, a)]
        near(f"{residue} {number} to {own}", min((math.dist(p, end[own]) for p in places), default=99), want, 0.006)
    for residue, chain, number, atom, own, want in STATIN:
        near(f"{residue} {number} {atom} to {own}", math.dist(second[residue, chain, number, atom], guest[own]), want, 0.006)
    for places, rows in ((end, BONDS), (guest, COPY)):
        for a, b, want in rows:
            near(f"bond {a} to {b}", math.dist(places[a], places[b]), want, 0.09)
    print(f"{len(first)} and {len(second)} atoms, {len(ACETYL) + len(STATIN)} distances and {len(BONDS) + len(COPY)} bonds: "
          + ("good" if not faults else "not good"))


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
            print(f"note: {entry}.pdb is not the file of 2026-12-24; the atoms count")
    for name, text in take(out).items():
        path = os.path.join(HERE, "extract", name)
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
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

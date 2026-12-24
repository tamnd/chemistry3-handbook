#!/usr/bin/env python3
"""Atoms of a protease, of an enzyme changed by aspirin, of insulin and of a lactamase: get four entries and check the numbers.

usage:
  python3 -I fetch.py DIR           download the entries to DIR, take the atoms, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files of extract/

The entries 4CHA, 5F19, 3I40 and 1FQG of the Protein Data Bank have the licence CC0 1.0. First download: 2026-12-24.
"""

import csv
import hashlib
import math
import os
import statistics
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://files.rcsb.org/download/"
HEAD = "chain,residue,number,atom,element,x,y,z"
TRIAD = {"57", "102", "195"}
HOLE = {("193", "N"), ("193", "CA"), ("194", "C"), ("194", "O"), ("195", "N")}
NEAR = {"205", "344", "348", "349", "385", "530", "534"}
MAIN = {"N", "CA", "C", "O"}
WANT = {        # name of the file: (entry, choice of the atoms)
    "triad.csv": ("4CHA.cif", lambda a: a[2] in TRIAD or (a[2], a[3]) in HOLE),
    "channel.csv": ("5F19.cif", lambda a: a[0] == "A" and a[2] in NEAR),
    "insulin.csv": ("3I40.cif", lambda a: a[3] in MAIN),
    "lactamase.csv": ("1FQG.cif", lambda a: a[3] in MAIN),
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def atoms(path):
    """Chain, residue, number, atom, element, x, y, z of each atom of the first model, first place only, without water."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    i = next(k for k, text in enumerate(lines) if text.startswith("_atom_site.group_PDB"))
    names = []
    while lines[i].startswith("_atom_site."):
        names.append(lines[i].split(".")[1].strip())
        i += 1
    while lines[i].startswith(("ATOM", "HETATM")):
        a = dict(zip(names, lines[i].split(), strict=True))
        i += 1
        if a["pdbx_PDB_model_num"] != "1" or a["label_alt_id"] not in ".A" or a["auth_comp_id"] == "HOH" or a["type_symbol"] == "H":
            continue
        code = a["pdbx_PDB_ins_code"].replace("?", "")
        yield (a["auth_asym_id"], a["auth_comp_id"], a["auth_seq_id"] + code, a["auth_atom_id"].strip('"'), a["type_symbol"].capitalize(),
               a["Cartn_x"], a["Cartn_y"], a["Cartn_z"])


def take(folder):
    out = {}
    for name, (entry, choose) in WANT.items():
        rows = [a for a in atoms(os.path.join(folder, entry)) if choose(a)]
        if name in ("insulin.csv", "lactamase.csv"):        # only links of the chain, and no ions or guests
            full = {}
            for a in rows:
                full.setdefault(a[:3], set()).add(a[3])
            rows = [a for a in rows if full[a[:3]] == MAIN]
        out[name] = "\n".join([HEAD, *(",".join(a) for a in rows)]) + "\n"
    return out


def units(name):
    """A list of (chain, residue, number, {atom: place}) in the order of the file."""
    out = []
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            who = (r["chain"], r["residue"], r["number"])
            if not out or out[-1][:3] != who:
                out.append((*who, {}))
            out[-1][3][r["atom"]] = tuple(float(r[k]) for k in "xyz")
    return out


def turn(a, b, c, d):
    """The turn about the bond from b to c, in degrees."""
    def less(p, q):
        return [x - y for x, y in zip(p, q, strict=True)]

    def dot(p, q):
        return sum(x * y for x, y in zip(p, q, strict=True))

    def across(p, q):
        return [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]

    one, two, three = less(b, a), less(c, b), less(d, c)
    m, n = across(one, two), across(two, three)
    return math.degrees(math.atan2(dot(across(m, n), two) / math.sqrt(dot(two, two)), dot(m, n)))


def links(name):
    """For each link: its length, the length of the bond from N to the next carbon atom, the turn, and the unit after it."""
    out, row = [], units(name)
    for one, two in zip(row, row[1:], strict=False):
        length = math.dist(one[3]["C"], two[3]["N"])
        if one[0] == two[0] and length < 1.6:
            out.append((length, math.dist(two[3]["N"], two[3]["CA"]), turn(one[3]["CA"], one[3]["C"], two[3]["N"], two[3]["CA"]), two[1]))
    return out


def near(what, got, want, by):
    if abs(got - want) > by:
        fault(f"{what}: {got:.4g}, and the chapter has {want}")


def check():
    triad = units("triad.csv")
    for chains, first, second in (("ABC", 282, 261), ("EFG", 274, 265)):
        at = {r[2]: r[3] for r in triad if r[0] in chains}
        near("serine to ring", 100 * math.dist(at["195"]["OG"], at["57"]["NE2"]), first, 0.5)
        near("ring to aspartate", 100 * math.dist(at["57"]["ND1"], at["102"]["OD1"]), second, 0.5)
    insulin = links("insulin.csv")
    off = sorted(180 - abs(a[2]) for a in insulin)
    near("links of insulin", len(insulin), 49, 0)
    near("length of a link", 100 * statistics.mean(a[0] for a in insulin), 132.8, 0.05)
    near("length of the next bond", 100 * statistics.mean(a[1] for a in insulin), 145.8, 0.05)
    near("links flatter than 10 degrees", sum(a < 10 for a in off), 48, 0)
    if not 3.5 < statistics.median(off) < 4:
        fault(f"half of the links are flatter than {statistics.median(off):.2f} degrees")
    big = links("lactamase.csv")
    other = [a for a in big if abs(a[2]) < 90]
    near("links of the lactamase", len(big), 262, 0)
    if [a[3] for a in other] != ["PRO"]:
        fault(f"links of the other form in front of {[a[3] for a in other]}")
    cork = next(r[3] for r in units("channel.csv") if r[2] == "530")
    near("the new ester", 100 * math.dist(cork["OG"], cork["C1A"]), 137, 1)
    print(f"{len(insulin)} links of insulin, half of them flatter than {statistics.median(off):.1f} degrees; {len(big)} links of the lactamase")


def sums():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (row.split() for row in f)}


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    for entry in sorted({e for e, _ in WANT.values()}):
        path = os.path.join(out, entry)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + entry, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != sums().get(entry):
                print(f"note: {entry} is not the file of 2026-12-24; the atoms count")
    for name, text in take(out).items():
        path = os.path.join(HERE, "extract", name)
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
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

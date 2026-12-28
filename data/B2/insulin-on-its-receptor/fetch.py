"""Insulin on a piece of its receptor from the Protein Data Bank (entry 4OGA): make the table of extract/ and measure what the book uses.

usage:
  python3 -I fetch.py DIR           download the entry to DIR, make the table again and compare it with that of extract/
  python3 -I fetch.py --write DIR   the same, and write the table
  python3 -I fetch.py --check       check the numbers only, without the network
"""

import csv
import io
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/pdbe/entry-files/download/4oga.cif"
HEAD = ("unit", "chain", "place", "atom", "x", "y", "z")
BRIDGES = ((("A", 6), ("A", 11)), (("A", 7), ("B", 7)), (("A", 20), ("B", 19)))
COUNT = {"A": 21, "B": 21, "E": 288, "F": 15}                 # amino acids that the crystal shows, as the book prints them

faults = []


def table(folder):
    """The α carbons of insulin (A, B) and of the receptor (E, F), and the sulfur atoms of insulin."""
    names, text = [], io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(HEAD)
    with open(os.path.join(folder, "4oga.cif"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.strip().split(".")[1])
            elif line.startswith("ATOM"):
                a = dict(zip(names, line.split()))
                chain, atom = a["auth_asym_id"], a["label_atom_id"]
                if chain in COUNT and (atom == "CA" or atom == "SG" and chain in "AB"):
                    w.writerow((a["auth_comp_id"], chain, a["auth_seq_id"], atom, a["Cartn_x"], a["Cartn_y"], a["Cartn_z"]))
    return text.getvalue()


def read():
    with open(os.path.join(HERE, "extract", "alpha-carbons.csv"), newline="", encoding="utf-8") as f:
        return {(r["chain"], int(r["place"]), r["atom"]): tuple(float(r[k]) for k in "xyz") for r in csv.DictReader(f)}


def check():
    p = read()
    for chain, book in COUNT.items():
        got = sum(k[0] == chain and k[2] == "CA" for k in p)
        print(f"chain {chain}: {got} amino acids")
        if got != book:
            faults.append(chain)
            print("fault: the book says", book)
    for a, b in BRIDGES:
        far = math.dist(p[(*a, "SG")], p[(*b, "SG")])
        print(f"sulfur {a[0]}{a[1]} to sulfur {b[0]}{b[1]}: {far:.2f}")
        if abs(far - 2.04) > 0.1:
            faults.append("bridge")
            print("fault: this is no bond between two atoms of sulfur")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        path = os.path.join(args[0], "4oga.cif")
        if not os.path.exists(path):
            request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        text, mine = table(args[0]), os.path.join(HERE, "extract", "alpha-carbons.csv")
        if write:
            with open(mine, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        with open(mine, encoding="utf-8", newline="") as f:
            if f.read() != text:
                faults.append("extract")
                print("fault: alpha-carbons.csv is not what the entry gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

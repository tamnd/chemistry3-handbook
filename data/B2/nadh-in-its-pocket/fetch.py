"""The carrier in the pocket of lactate dehydrogenase (Protein Data Bank, entry 1I10): make the two tables of extract/ and check the numbers.

usage:
  python3 -I fetch.py DIR           download the entry to DIR, make the tables again and compare them with those of extract/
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
URL = "https://www.ebi.ac.uk/pdbe/entry-files/download/1i10.cif"
HEAD = ("unit", "place", "atom", "element", "x", "y", "z")
NAMES = {"NAI": "NADH", "OXM": "guest"}
AROUND = (29, 51, 105, 135, 137, 160, 168, 192, 247)          # the amino acids of pocket.csv
# from which atom to which atom, and the distance in angstrom that the book uses
TOUCH = [(("NADH", "C4N"), ("guest", "C1"), 3.29), (("His", 192, "NE2"), ("guest", "O1"), 2.90), (("Arg", 105, "NE"), ("guest", "O1"), 2.99),
         (("Arg", 168, "NH1"), ("guest", "O3"), 2.72), (("Arg", 168, "NH2"), ("guest", "O2"), 2.96), (("Asp", 51, "OD1"), ("NADH", "O2B"), 2.46),
         (("Asp", 51, "OD2"), ("NADH", "O3B"), 2.68), (("Val", 135, "O"), ("NADH", "N7N"), 2.85), (("NADH", "C4N"), ("NADH", "N6A"), 17.7)]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def tables(path):
    """The two tables as text, from the first chain of the entry."""
    names, rows = [], []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("_atom_site."):
                names.append(line.strip().split(".")[1])
            elif line.startswith(("ATOM", "HETATM")):
                a = dict(zip(names, line.split()))
                if a["auth_asym_id"] != "A" or a["label_comp_id"] in ("HOH", "ACT") or a["label_alt_id"] not in (".", "A"):
                    continue
                unit = a["auth_comp_id"]
                rows.append((NAMES.get(unit, unit.capitalize()), int(a["auth_seq_id"]), a["label_atom_id"].strip('"'), a["type_symbol"].capitalize(),
                             a["Cartn_x"], a["Cartn_y"], a["Cartn_z"]))
    parts = {"pocket.csv": [r for r in rows if r[0] in ("NADH", "guest")] + [r for r in rows if r[0] not in ("NADH", "guest") and r[1] in AROUND],
             "chain.csv": [r for r in rows if r[2] == "CA"]}
    out = {}
    for name, part in parts.items():
        text = io.StringIO()
        w = csv.writer(text, lineterminator="\n")
        w.writerow(HEAD)
        w.writerows(part)
        out[name] = text.getvalue()
    return out


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows, chain = read("pocket.csv"), read("chain.csv")
    count = {k: sum(r["unit"] == k for r in rows) for k in ("NADH", "guest")}
    print(f"{len(chain)} amino acids, {count['NADH']} atoms of NADH, {count['guest']} atoms of the guest")
    if (len(chain), count["NADH"], count["guest"]) != (331, 44, 6):
        fault("the book says 331 amino acids, 44 atoms and 6 atoms")

    def find(key):
        if len(key) == 2:
            return next(r for r in rows if (r["unit"], r["atom"]) == key)
        return next(r for r in rows if (r["unit"], int(r["place"]), r["atom"]) == key)
    for a, b, far in TOUCH:
        d = math.dist(*[[float(find(k)[x]) for x in "xyz"] for k in (a, b)])
        print(*a, "to", *b, f"{d:.2f}")
        if abs(d - far) > (0.06 if far > 9 else 0.006):
            fault(f"the book says {far}")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        path = os.path.join(args[0], "1i10.cif")
        if not os.path.exists(path):
            request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        for name, text in tables(path).items():
            mine = os.path.join(HERE, "extract", name)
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

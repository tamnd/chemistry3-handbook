#!/usr/bin/env python3
"""The sixty substances of the milestone of F4: check the table against the records of PubChem.

usage:
  python3 -I fetch.py DIR       download the sixty records to DIR (about ten minutes) and compare them with the table
  python3 -I fetch.py --check   check the table only, without the network
"""

import collections
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SERVICE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{}/JSON?heading=Names+and+Identifiers"

faults = []


def fault(row, text):
    faults.append(text)
    print(f"fault: {row['no']} {row['name']}: {text}")


def table():
    with open(os.path.join(HERE, "extract", "substances.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count(formula):
    """The atoms of a formula. It may have brackets, and * or . before the waters of a crystal."""
    out = collections.Counter()
    for part in re.split(r"[*.]", formula):
        many, rest = re.fullmatch(r"(\d*)(.+)", part.strip()).groups()
        stack = [collections.Counter()]
        for opens, closes, times, symbol, n in re.findall(r"([(\[])|([)\]])(\d*)|([A-Z][a-z]?)(\d*)", rest):
            if opens:
                stack.append(collections.Counter())
            elif closes:
                inner = stack.pop()
                for s, k in inner.items():
                    stack[-1][s] += k * int(times or 1)
            else:
                stack[-1][symbol] += int(n or 1)
        for s, k in stack[0].items():
            out[s] += k * int(many or 1)
    return out


def heavy(line):
    """The atoms of a line of SMILES without the hydrogens."""
    out = collections.Counter()
    for inside, plain in re.findall(r"\[([^\]]*)\]|(Cl|Br|[BCNOPSFI])", line):
        out[re.match(r"[A-Z][a-z]?", inside)[0] if inside else plain] += 1
    return out


def digit(number):
    """The last digit of a CAS number is the check digit: each other digit times its place from the right."""
    digits = number.replace("-", "")
    return sum(i * int(d) for i, d in enumerate(reversed(digits[:-1]), 1)) % 10 == int(digits[-1])


def check(rows):
    if [r["no"] for r in rows] != [str(i) for i in range(1, 61)]:
        print("fault: the numbers are not 1 to 60")
        faults.append("numbers")
    for r in rows:
        atoms = count(r["formula"])
        del atoms["H"]
        if atoms != heavy(r["smiles"]):
            fault(r, "the line and the formula have different atoms")
        if not re.fullmatch(r"\d{2,7}-\d\d-\d", r["cas"]) or not digit(r["cas"]):
            fault(r, "the CAS number does not pass its check digit")
        if not re.fullmatch(r"[A-Z]{14}-[A-Z]{10}-[A-Z]", r["inchikey"]):
            fault(r, "this is no InChIKey")
    for name in ("name", "inchikey", "cas", "pubchem"):
        if len({r[name] for r in rows}) != len(rows):
            print(f"fault: two rows have the same {name}")
            faults.append(name)
    print(f"{len(rows)} substances, {sum(1 for r in rows if r['use'] != 'nan')} with a use")


def values(section, heading):
    """All the strings under a heading of a record."""
    if section.get("TOCHeading") == heading:
        return [s["String"] for i in section.get("Information", []) for s in i["Value"].get("StringWithMarkup", [])]
    return [v for s in section.get("Section", []) for v in values(s, heading)]


def fetch(rows, out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    changed = 0
    for r in rows:
        name = f"compound-{r['pubchem']}.json"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SERVICE.format(r["pubchem"]), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        with open(path, "rb") as f:
            data = f.read()
        changed += hashlib.sha256(data).hexdigest() != want.get(name)
        record = json.loads(data)["Record"]
        for heading, value in (("SMILES", r["smiles"]), ("InChIKey", r["inchikey"]), ("CAS", r["cas"])):
            if value not in values(record, heading):
                fault(r, f"{value} is not in the record under {heading}")
        if count(r["formula"]) not in [count(f) for f in values(record, "Molecular Formula") if re.fullmatch(r"[A-Za-z0-9().]+", f)]:
            fault(r, "the formula is not in the record")
    if changed:
        print(f"note: {changed} records are not the files of 2026-12-23; the comparison above decides")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    rows = table()
    if args[0] != "--check":
        fetch(rows, args[0])
    check(rows)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

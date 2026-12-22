#!/usr/bin/env python3
"""Thirty old names and their systematic names: check the table against the records of PubChem.

usage:
  python3 -I fetch.py DIR       download thirty-one records to DIR (about three minutes) and compare them with the tables
  python3 -I fetch.py --check   check the tables only, without the network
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
CARVACROL = "10364"                 # its key stands in the line of thymol in lab-table.csv, on purpose
WRONG = {"thymol", "citric acid"}   # the two lines of lab-table.csv that are wrong on purpose

faults = []


def fault(name, text):
    faults.append(text)
    print(f"fault: {name}: {text}")


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count(formula):
    return collections.Counter({s: int(n or 1) for s, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)})


def heavy(line):
    return collections.Counter(a.upper() for a in re.findall(r"Cl|Br|[BCNOPSFIcnos]", line))


def check(rows, printed):
    if [r["no"] for r in rows] != [str(i) for i in range(1, 31)] or [r["old_name"] for r in rows] != [r["old_name"] for r in printed]:
        fault("tables", "the numbers or the names are not in order")
    for r in rows:
        atoms = count(r["formula"])
        del atoms["H"]
        if atoms != heavy(r["smiles"]):
            fault(r["old_name"], "the line and the formula have different atoms")
        if not re.fullmatch(r"[A-Z]{14}-UHFFFAOYSA-N", r["inchikey"]):
            fault(r["old_name"], "this is no InChIKey without a hand")
    if len({r["inchikey"] for r in rows}) != 30:
        fault("names.csv", "two rows have the same key")
    parts = ("systematic_name", "formula", "inchikey")
    differ = {a["old_name"] for a, b in zip(rows, printed) if any(a[p] != b[p] for p in parts)}
    if differ != WRONG:
        fault("lab-table.csv", f"the lines that differ are {sorted(differ)}")
    print(f"{len(rows)} names, {len(differ)} of them wrong on purpose in lab-table.csv")


def values(section, heading):
    """All the strings under a heading of a record."""
    if section.get("TOCHeading") == heading:
        return [s["String"] for i in section.get("Information", []) for s in i["Value"].get("StringWithMarkup", [])]
    return [v for s in section.get("Section", []) for v in values(s, heading)]


def fetch(rows, printed, out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    thymol = next(r for r in printed if r["old_name"] == "thymol")
    changed = 0
    for r in [*rows, dict(thymol, pubchem=CARVACROL, old_name="carvacrol", smiles="")]:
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
        known = [record["RecordTitle"], *values(record, "Depositor-Supplied Synonyms"), *values(record, "MeSH Entry Terms")]
        # "DL-Tartaric acid" counts too: a prefix for the hand may stand before the name
        if not any(re.fullmatch("([dl+-]+-)?" + re.escape(r["old_name"]), v.lower()) for v in known):
            fault(r["old_name"], "the old name is not in the record")
        for heading, value in (("SMILES", r["smiles"]), ("InChIKey", r["inchikey"]), ("Molecular Formula", r["formula"])):
            if value and value not in values(record, heading):
                fault(r["old_name"], f"{value} is not in the record under {heading}")
    if changed:
        print(f"note: {changed} records are not the files of 2026-12-23; the comparison above decides")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    rows, printed = table("names.csv"), table("lab-table.csv")
    if args[0] != "--check":
        fetch(rows, printed, args[0])
    check(rows, printed)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Ten words from the lists of ingredients: check the table against the records of PubChem.

usage:
  python3 -I fetch.py DIR       download the ten records to DIR (about one minute) and compare them with the table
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
# The ending of a word, and the group that it promises.
ENDINGS = (("alcohol", "alcohol"), ("ol", "alcohol"), ("acetate", "ester"), ("one", "ketone"), ("acid", "acid"))

faults = []


def fault(row, text):
    faults.append(text)
    print(f"fault: {row['no']} {row['word']}: {text}")


def table():
    with open(os.path.join(HERE, "extract", "words.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def heavy(text):
    """The atoms of a formula or of a line of SMILES, without the hydrogens."""
    out = collections.Counter()
    for symbol, n in re.findall(r"([A-Z][a-z]?)(\d*)", text):
        out[symbol] += int(n or 1)
    del out["H"]
    return out


def groups(line):
    """The groups that the ten lines have, read from the pieces of the line."""
    out = set()
    if re.search(r"C\(=O\)O(?![A-Za-z(])", line):
        out.add("acid")
    if re.search(r"C\(=O\)O?C|OC\(=O\)C", line):
        out.add("ester" if re.search(r"OC\(=O\)", line) else "ketone")
    if re.search(r"(?<!=)O(?=$|\))", line.replace("C(=O)O", "")):
        out.add("alcohol")
    if re.search(r"C=O$", line):
        out.add("aldehyde")
    return out


def promised(word):
    for ending, group in ENDINGS:
        if word.lower().endswith(ending):
            return group
    return None


def check(rows):
    if [r["no"] for r in rows] != [str(i) for i in range(1, 11)]:
        print("fault: the numbers are not 1 to 10")
        faults.append("numbers")
    for r in rows:
        if heavy(r["formula"]) != heavy(re.sub(r"\d", "", r["smiles"])):
            fault(r, "the line and the formula have different atoms")
        group = promised(r["word"])
        tells = "nothing" if group is None else "true" if group in groups(r["smiles"]) else "false"
        if tells != r["tells"]:
            fault(r, f"the ending promises {group}, the line has {sorted(groups(r['smiles']))}")
    print(f"{len(rows)} words:", dict(collections.Counter(r["tells"] for r in rows)))


def strings(section):
    """All the strings of a part of a record."""
    here = [s["String"] for i in section.get("Information", []) for s in i["Value"].get("StringWithMarkup", [])]
    return here + [v for s in section.get("Section", []) for v in strings(s)]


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
        have = [s.lower() for s in strings(json.loads(data)["Record"])]
        for column in ("word", "name", "formula", "smiles"):
            if r[column].lower() not in have:
                fault(r, f"{r[column]} is not in the record")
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

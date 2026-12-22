#!/usr/bin/env python3
"""Twelve numbers of the abstract of Schroeder and others (2016), a survey of laboratory habits: check the typed numbers.

usage:
  python3 -I fetch.py DIR       get the record of the article at OpenAlex, keep its abstract in DIR and look for the numbers in it
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RECORD = "https://api.openalex.org/works/doi:10.1016/j.jchas.2015.03.001"
ABSTRACT = "abstract.txt"
# the words of the abstract round the numbers, in the order of the columns of a row: university, state, industry
WORDS = {
    "answers": "academic ( n = {}), government ( n = {}) and industry ( n = {})",
    "coat_percent": "lab coat ({2}%) and eye protection (",
    "eye_protection_percent": "eye protection ({2}%) than respondents",
    "risk_form_percent": "fewer researchers from academia ({}%)",
    "university": "from academic ({coat_percent}% and {eye_protection_percent}%, respectively)",
    "state": "government labs ({coat_percent}% and {eye_protection_percent}%, respectively)",
    "forms": "government and industry researchers ({}% and {}%, respectively)",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "shares.csv"), newline="", encoding="utf-8") as f:
        return {r["group"]: {k: int(v) for k, v in r.items() if k != "group"} for r in csv.DictReader(f)}


def check():
    rows = table()
    if list(rows) != ["university", "state", "industry"]:
        fault("the groups are not university, state and industry")
        return
    for group, r in rows.items():
        for k in ("coat_percent", "eye_protection_percent", "risk_form_percent"):
            p = r[k] / 100
            if not 0 < p < 1:
                fault(f"{group}, {k}: {r[k]} is no share")
            print(f"{group}, {k}: {r[k]} +- {100 * (p * (1 - p) / r['answers']) ** 0.5:.1f}")
    for k in ("coat_percent", "eye_protection_percent"):
        if not rows["university"][k] < rows["state"][k] < rows["industry"][k]:
            fault(f"{k}: the abstract has the order university, state, industry")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    request = urllib.request.Request(RECORD, headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=120) as r:
        index = json.load(r)["abstract_inverted_index"]
    places = {i: word for word, where in index.items() for i in where}
    text = " ".join(places[i] for i in sorted(places)) + "\n"
    with open(os.path.join(out, ABSTRACT), "w", encoding="utf-8") as f:
        f.write(text)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if hashlib.sha256(text.encode()).hexdigest() != want[ABSTRACT]:
        print("the abstract is not letter for letter that of 2026-12-23")
    rows = table()
    for k, words in WORDS.items():
        if k in rows:
            s = words.format(**rows[k])
        elif k == "forms":
            s = words.format(rows["state"]["risk_form_percent"], rows["industry"]["risk_form_percent"])
        else:
            s = words.format(*(r[k] for r in rows.values()))
        if s not in " ".join(text.split()):
            fault(f"the abstract does not have {s!r}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

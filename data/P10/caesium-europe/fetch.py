#!/usr/bin/env python3
"""Caesium-137 in the soil of western Europe and in the land behind six rivers, from two open papers.

usage:
  python3 -I fetch.py --check        check the tables by themselves, without the network
  python3 -I fetch.py RIVERS REGION  the same, and make rivers.csv again from the saved text of the papers:
    RIVERS  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11189920/fullTextXML
    REGION  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7366645/fullTextXML
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = ["year", "Loire", "Meuse", "Moselle", "Rhine", "Rhone", "Seine"]


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def rivers(text):
    """The rows of Table 1: a year and six numbers."""
    table = re.search(r"<table-wrap.*?</table-wrap>", text, re.S)[0]
    rows = [[re.sub("<[^>]+>", "", c).strip() for c in re.findall(r"<t[dh].*?</t[dh]>", r, re.S)] for r in re.findall(r"<tr.*?</tr>", table, re.S)]
    return [r for r in rows if len(r) == 7]


def main():
    r, region, fields = read("rivers.csv"), read("region.csv"), read("fields.csv")
    faults = []
    if r[0] != HEAD or [int(x[0]) for x in r[1:]] != list(range(1945, 1989)):
        faults.append("rivers.csv does not have its 44 years")
    old = {n: sum(int(x[i]) for x in r[1:] if int(x[0]) < 1986) for i, n in enumerate(HEAD) if i}
    if (old["Seine"], old["Loire"], old["Rhine"]) != (3600, 4144, 7627):
        faults.append("the sums of the years before 1986 have changed")
    v = {(a, b): float(c) for a, b, c, _ in region[1:]}
    left = v["tests", "1963"] * 2 ** (-22.8 / 30.08)
    if abs(left - v["tests", "April 1986"]) > 0.05 or abs(v["Chernobyl", "April 1986"] * 2 ** (-23.3 / 30.08) - v["Chernobyl", "2009"]) > 0.05:
        faults.append("the balance of the region does not follow the decay")
    if len(fields) != 5:
        faults.append("fields.csv does not have its four fields")
    if len(sys.argv) == 3:
        with open(sys.argv[1], encoding="utf-8") as f:
            if rivers(f.read()) != r[1:]:
                faults.append("rivers.csv differs from Table 1 of the paper")
        with open(sys.argv[2], encoding="utf-8") as f:
            text = re.sub(r"<[^>]+>", "", f.read()).replace(",", "").replace("\u2009", " ").replace("\u00a0", " ")
        faults += [f"{x[0]}: {x[1]} is not in the paper" for x in fields[1:] if x[1] not in text]
        faults += [f"{a}, {b}: {c} \u00b1 {d} is not in the paper" for a, b, c, d in region[1:] if not re.search(rf"{re.escape(c)}\s*\u00b1\s*{re.escape(d)}", text)]
    print("\n".join(faults) or f"{len(r) - 1} years, {len(region) - 1} amounts and {len(fields) - 1} fields, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())

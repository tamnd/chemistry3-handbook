#!/usr/bin/env python3
"""The Chemical Safety Board's list of 261 incidents in laboratories, 2001 to 2018: make our extract again and check its counts.

usage:
  python3 -I fetch.py DIR       download the list to DIR, compare its checksum, and compare our extract with it line by line
  python3 -I fetch.py --write DIR   the same, but write the extract
  python3 -I fetch.py --check   check the extract only, without the network

To read the list, the program needs pdftotext.
"""

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "csb_laboratory_incident_data.pdf"
URL = "https://www.csb.gov/assets/1/6/" + NAME
FIELDS = ["number", "year", "month", "kind", "dead", "injured"]
BY_YEAR = {2001: 4, 2002: 3, 2004: 1, 2005: 1, 2006: 39, 2007: 44, 2008: 38, 2009: 5, 2010: 5, 2011: 37, 2012: 25, 2013: 16, 2014: 13, 2015: 11, 2016: 7, 2017: 2, 2018: 10}
BY_KIND = {"school": (66, 185), "university": (144, 200), "other": (51, 104)}        # incidents and injured people

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def kind(place):
    """The kind of a place by the words of its name. This rule is ours and not the Board's."""
    p = place.lower()
    if re.search(r"schools?\b(?! of)|academy|\bprep", p):
        return "school"
    if re.search(r"universit|college|institute of tech|virginia tech|polytech", p):
        return "university"
    return "other"


def rows_of(text):
    out = []
    for line in text.splitlines():
        m = re.match(r"\s*(\d{4})-(\d\d)-\d\d\s+(.*?)\s+(\d+)\s+(\d+)\s*$", line)
        if m:
            place = re.split(r"\s{2,}", m[3])[0]
            out.append([str(len(out) + 1), m[1], str(int(m[2])), kind(place), m[4], m[5]])
        elif re.search(r"\d{4}-\d\d-\d\d", line):
            fault(f"a line of the list was not read: {line.strip()}")
    return out


def extract():
    with open(os.path.join(HERE, "extract", "incidents.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = [{k: r[k] if k == "kind" else int(r[k]) for k in FIELDS} for r in extract()]
    if [r["number"] for r in rows] != list(range(1, 262)):
        fault("the numbers do not run from 1 to 261")
    when = [(r["year"], r["month"]) for r in rows]
    if when != sorted(when):
        fault("the incidents are not in the order of time")
    years = {}
    for r in rows:
        years[r["year"]] = years.get(r["year"], 0) + 1
    if years != BY_YEAR:
        fault(f"incidents by year: {years}")
    for k, want in BY_KIND.items():
        mine = [r for r in rows if r["kind"] == k]
        if (len(mine), sum(r["injured"] for r in mine)) != want:
            fault(f"{k}: {len(mine)} incidents and {sum(r['injured'] for r in mine)} injured")
        print(f"{k}: {len(mine)} incidents, {sum(r['injured'] for r in mine)} injured, {sum(r['injured'] for r in mine) / len(mine):.1f} for each")
    none = sum(r["dead"] + r["injured"] == 0 for r in rows)
    total = (len(rows), sum(r["dead"] for r in rows), sum(r["injured"] for r in rows), none)
    if total != (261, 10, 489, 76):
        fault(f"incidents, dead, injured, nobody hurt: {total}")
    print(f"{total[0]} incidents, {total[1]} dead, {total[2]} injured, {none} with nobody hurt, {100 * none / len(rows):.1f} percent")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file of 2026-12-23; compare the counts by eye")
    rows = rows_of(subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace"))
    if write:
        with open(os.path.join(HERE, "extract", "incidents.csv"), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([FIELDS, *rows])
    elif rows != [[r[k] for k in FIELDS] for r in extract()]:
        fault("the extract is not what the list gives")


def main(args):
    if len(args) not in (1, 2) or (len(args) == 2) != (args[0] == "--write"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[-1], len(args) == 2)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

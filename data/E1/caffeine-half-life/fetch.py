#!/usr/bin/env python3
"""The half-life of caffeine in groups of people, from the abstracts of five papers.

usage:
  python3 -I fetch.py DIR       get the abstracts into DIR, look for the numbers in them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "groups.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    for r in rows:
        value = float(r["half_life_h"])
        if value <= 0 or r["low_h"] and not float(r["low_h"]) < value < float(r["high_h"]):
            fault(f"{r['group']}: the value is not inside its range")
    values = [float(r["half_life_h"]) for r in rows]
    print(f"{len(rows)} groups from {len({r['paper'] for r in rows})} papers, half-lives from {min(values):g} to {max(values):g} h")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for paper, doi in sorted({(r["paper"], r["doi"]) for r in table()}):
        path = os.path.join(out, paper + ".txt")
        if not os.path.exists(path):
            query = urllib.parse.urlencode({"query": f'DOI:"{doi}"', "format": "json", "resultType": "core", "pageSize": 1})
            request = urllib.request.Request(SEARCH + query, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r:
                found = json.load(r)["resultList"]["result"][0]
            text = found["title"] + "\n" + html.unescape(re.sub(r"<[^>]*>", " ", found["abstractText"])) + "\n"
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            time.sleep(10)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for r in table():
            if r["paper"] == paper:
                for k in ("half_life_h", "low_h", "high_h", "people"):
                    if r[k] and not re.search(rf"(?<![\d.]){re.escape(r[k])}(?![\d]|\.\d)", text):
                        fault(f"the abstract of {paper} has no number {r[k]} for {r['group']}")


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

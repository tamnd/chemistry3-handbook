#!/usr/bin/env python3
"""A survey of 502 adults in the United States on cleaning at home (Gharpure and others, 2020): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the text of the article to DIR and look for each number in it
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "PMC7315790.xml"
ADDRESS = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7315790/fullTextXML"
# the words of the article round each number
WORDS = {
    "water": "{}% responded that only room temperature water",
    "vinegar": "{}% that bleach should not be mixed with vinegar",
    "ammonia": "{}% that bleach should not be mixed with ammonia",
    "eyes": "{}% responded that eye protection was recommended",
    "gloves": "{}% responded that gloves were recommended",
    "hands": "{}% responded that handwashing was recommended",
    "air": "{}% that adequate ventilation was recommended",
    "sure-strong": "({}%) of respondents strongly agreed",
    "sure-some": "{}% somewhat agreed that they knew how to clean and disinfect their home safely",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "answers.csv"), newline="", encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def check():
    rows = table()
    if set(rows) != set(WORDS):
        fault("the rows are not the nine answers")
    for r in rows.values():
        if not 0 < int(r["percent"]) < 100 or r["kind"] not in ("knowledge", "own view"):
            fault(f"{r['id']}: {r['percent']}, {r['kind']}")
    sure = int(rows["sure-strong"]["percent"]) + int(rows["sure-some"]["percent"])
    print(f"{sure} percent say that they know how to clean safely, {rows['vinegar']['percent']} percent know the pair with vinegar")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(ADDRESS, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if hashlib.sha256(data).hexdigest() != want[NAME]:
        print("note: the file is not the one of 2026-12-23; the look for the numbers still counts")
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", data.decode("utf-8")))
    for key, r in table().items():
        if WORDS[key].format(r["percent"]) not in text:
            fault(f"{key}: {r['percent']} percent is not in the text with its words")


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

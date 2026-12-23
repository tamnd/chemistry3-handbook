#!/usr/bin/env python3
"""How the number of a sunscreen changes with the amount, from the abstracts of four papers.

usage:
  python3 -I fetch.py DIR       get the abstracts into DIR, look for the words and the numbers in them, then check the table
  python3 -I fetch.py --check   check the table only, without the network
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
    with open(os.path.join(HERE, "extract", "studies.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    for r in rows:
        amounts = [float(x) for x in r["amounts_mg_cm2"].split()]
        if amounts != sorted(amounts) or 2 not in amounts or 1 not in amounts:
            fault(f"{r['paper']}: the amounts need 1 and 2 mg on a square centimetre, in order")
    print(f"{len(rows)} papers, and {len({r['words_of_the_paper'] for r in rows})} answers")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for paper, doi in sorted({(r["paper"], r["doi"]) for r in table()}):
        path = os.path.join(out, paper + ".txt")
        if not os.path.exists(path):
            query = urllib.parse.urlencode({"query": f'DOI:"{doi}"', "format": "json", "resultType": "core", "pageSize": 1})
            request = urllib.request.Request(SEARCH + query, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r:
                found = json.load(r)["resultList"]["result"][0]
            text = found["title"] + "\n" + html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", " ", found["abstractText"])) + "\n"
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            time.sleep(10)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for r in table():
            if r["paper"] == paper:
                for words in [r["words_of_the_paper"], r["people"], *r["label_numbers"].split()]:
                    if words not in text:
                        fault(f"the abstract of {paper} does not have {words}")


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

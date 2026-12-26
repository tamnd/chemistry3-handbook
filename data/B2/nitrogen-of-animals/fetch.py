#!/usr/bin/env python3
"""In which form six animals give off their nitrogen, from the abstracts of six papers.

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
    with open(os.path.join(HERE, "extract", "shares.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    for r in rows:
        given = [float(r[k]) for k in ("ammonia_high", "urea_high", "uric_acid", "other") if r[k]]
        if sum(given) > 100.05:
            fault(f"{r['animal']}: the parts are more than 100 percent")
        if all(r[k] for k in ("ammonia_high", "urea_high", "uric_acid", "other")) and abs(sum(given) - 100) > 0.05:
            fault(f"{r['animal']}: the parts do not make 100 percent")
        for k in ("ammonia", "urea"):
            if r[k + "_low"] and float(r[k + "_low"]) > float(r[k + "_high"]):
                fault(f"{r['animal']}: the range of {k} is upside down")
    print(f"{len(rows)} animals, {sum(1 for r in rows if not r['ammonia_low'])} without a number for ammonia")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for r in table():
        path = os.path.join(out, r["paper"] + ".txt")
        if not os.path.exists(path):
            query = urllib.parse.urlencode({"query": f'DOI:"{r["doi"]}"', "format": "json", "resultType": "core", "pageSize": 1})
            request = urllib.request.Request(SEARCH + query, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as answer:
                found = json.load(answer)["resultList"]["result"][0]
            text = found["title"] + "\n" + html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", " ", found["abstractText"])) + "\n"
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            time.sleep(10)
        with open(path, encoding="utf-8") as f:
            text = " ".join(f.read().split())
        for words in r["words_of_the_paper"].split("|"):
            if words not in text:
                fault(f"the abstract of {r['paper']} does not have {words}")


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

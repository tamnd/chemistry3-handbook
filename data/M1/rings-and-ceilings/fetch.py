#!/usr/bin/env python3
"""Rings and ceilings: get the text of the two reviews, look for the numbers in it, and compute the ceilings again.

usage:
  python3 -I fetch.py DIR       download the two texts to DIR, compare the numbers with them, then check the table
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import hashlib
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:{}&metadataPrefix=pmc"
# the words in the text of each review, without tags and spaces; the third heat has the name of another ring there, see CITATION.md
WORDS = {"PMC4793204": ["δVL=−12.2", "δCL=−13.8", "δVL=−20", "βMeδVL(ΔHp,=−13.8", "δDL=−62.5", "δCL=−41.3", "δVL=−28.6", "(βMeδVL,1M)=34", "(δDL,1M)=46",
                        "(δCL,1M)=62", "(δVL,1M)=155"],
         "PMC12167886": ["−39.6", "−5.4"]}
faults = []


def words(folder):
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: value for value, name in (line.split() for line in f)}
    for name, some in WORDS.items():
        path = os.path.join(folder, name + ".xml")
        urllib.request.urlretrieve(PAGE.format(name[3:]), path)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        text = html.unescape(re.sub(r"<[^>]+>", "", text[text.index("<article"):]))  # the head has the hour of the request
        text = re.sub(r"\s+", "", text)
        with open(os.path.join(folder, name + ".txt"), "w", encoding="utf-8") as f:
            f.write(text)
        if hashlib.sha256(text.encode("utf-8")).hexdigest() != sums[name + ".txt"]:
            print(f"{name}: the text is not the one that we read; the numbers are looked for all the same")
        for w in some:
            if w not in text:
                faults.append(f"{name}: {w} is not in the text")
        time.sleep(2)


def check():
    with open(os.path.join(HERE, "extract", "lactones.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 5:
        faults.append(f"{len(rows)} rows in place of 5")
    for r in rows:
        if r["heat"] and r["entropy"]:
            t = 1000 * float(r["heat"]) / float(r["entropy"]) - 273.15
            print(f"{r['lactone']}: computed {t:.0f} °C, printed {r['ceiling'] or 'nothing'}")
            if r["ceiling"] and abs(t - float(r["ceiling"])) > 2.5:
                faults.append(f"{r['lactone']}: the ceiling does not follow from the heat and the entropy")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        os.makedirs(sys.argv[1], exist_ok=True)
        words(sys.argv[1])
    check()
    for f in faults:
        print("fault:", f)
    print("no fault" if not faults else f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()

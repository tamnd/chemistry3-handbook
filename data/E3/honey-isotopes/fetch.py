#!/usr/bin/env python3
"""Carbon isotope values of 33 honeys from Lebanon and of their protein.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the open copy of the paper into DIR, look for the numbers in its Table 1, then check

Source: El Hawari and others, Journal of Mass Spectrometry 56 (2021) e4730, Table 1.
Date of the first download: 2026-12-28.
"""

import csv
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8244054/fullTextXML"
SYRUP = -9.7
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "honeys.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    if [r["jar"] for r in rows()] != [str(i) for i in range(1, 34)]:
        fault("a jar is missing")
    for r in rows():
        if not r["protein_permil"]:
            continue
        honey, protein = float(r["honey_permil"]), float(r["protein_permil"])
        difference, share = float(r["difference_as_printed"]), float(r["share_as_printed_percent"])
        ours = 100 * (honey - protein) / (SYRUP - protein)
        if abs(protein - honey - difference) > 0.15:
            print(f"note: jar {r['jar']}: the values give {protein - honey:.1f} and the paper prints {difference:.1f}")
        elif abs(ours - share) > 0.9:
            print(f"note: jar {r['jar']}: the values give {ours:.1f} percent and the paper prints {share}")
    false = [r for r in rows() if r["call_of_the_authors"] == "false"]
    print(f"{len(rows())} jars, {len(false)} called false, {sum(r['from'] == 'beekeeper' for r in false)} of them from beekeepers")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "paper.xml")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        text = re.sub(r"<[^>]*>", " ", f.read()).replace("\u2212", "-")
    for r in rows():
        found = re.search(rf"\bS{r['jar']}\s+[A-Z][a-z]+.*?(?=\bS{int(r['jar']) + 1}\s+[A-Z][a-z]+|Abbreviations)", text, re.DOTALL)
        for k in ("honey_permil", "protein_permil", "share_as_printed_percent"):
            if r[k] and not (found and re.search(rf"(?<![\d.]){re.escape(r[k])}(?![\d.])", found[0])):
                fault(f"paper.xml: jar {r['jar']}, {k} {r[k]}")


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

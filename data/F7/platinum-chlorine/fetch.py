#!/usr/bin/env python3
"""The platinum-chlorine bands of six complexes in the far infrared, from two open papers.

usage:
  python fetch.py --check     check the list, without the network
  python fetch.py FOLDER      get the text of the two papers into FOLDER and look for each number there
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/{}/fullTextXML"
PAPER = {"regiec2025": "PMC12786457", "gwee2019": "PMC6649127"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "bands.csv"), newline="", encoding="utf-8") as f:
        return [{**r, "bands_cm-1": [int(v) for v in r["bands_cm-1"].split()]} for r in csv.DictReader(f)]


def check():
    for r in rows():
        bands = r["bands_cm-1"]
        if not (len(bands) in (1, 2) and all(300 < v < 370 for v in bands) and r["form"] in ("cis", "trans")):
            fault(f"list {r['list']} looks wrong")
        count = 2 if r["form"] == "cis" else 1                                  # what Chapter 9 predicts for the two Pt-Cl bonds
        print(f"{r['list']} {r['complex']:9} {r['form']:5} predicted {count}, seen {len(bands)}" + ("" if count == len(bands) else "  <- fewer than predicted"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    text = {}
    for key, number in PAPER.items():
        path = os.path.join(out, key + ".xml")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(number), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(3)
        with open(path, encoding="utf-8") as f:
            text[key] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))
    peaks = re.findall(r"Far-IR-ATR ν \[cm −1 \]: ((?:\d+ \(ν a?s? ?(?:Cl-Pt|Pt-Cl)\)(?:, )?)+)", text["regiec2025"])
    found = [[int(v) for v in re.findall(r"(\d+) \(", p)] for p in peaks]
    mine = [r["bands_cm-1"] for r in rows() if r["source"] == "regiec2025"]
    if found != mine:
        fault(f"the paper has {found}")
    if "only one stretching vibration observed at 323 cm" not in text["gwee2019"]:
        fault("the second paper does not have the sentence on 323")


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

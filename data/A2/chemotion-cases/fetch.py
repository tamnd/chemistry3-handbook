#!/usr/bin/env python3
"""Two lists of carbon lines of the Chemotion Repository: get them again, and check the copy.

usage:
  python3 -I fetch.py DIR       ask DataCite for the two records, read the lines from the descriptions, compare them
  python3 -I fetch.py --check   check the copy in extract/ only, without the network
"""

import csv
import hashlib
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COPY = os.path.join(HERE, "extract", "carbon-lines.csv")
RECORDS = {"4-propan-2-ylbenzaldehyde": "10.14272/wtwbuqjhjguzcy-uhfffaoysa-n/chmo0000595",
           "2,4,6-trimethylbenzaldehyde": "10.14272/hikrjhfhgkzkri-uhfffaoysa-n/chmo0000595"}
# the lists of the book, typed by hand: shift and number of carbon atoms
PRINTED = {"4-propan-2-ylbenzaldehyde": "192.1 156.4 134.7 130.1x2 127.3x2 34.6 23.8x2",
           "2,4,6-trimethylbenzaldehyde": "193.1 143.9 141.6x2 130.6x2 130.1 21.6 20.6x2"}


def read(text):
    rows = []
    for shift, words in re.findall(r"(\d+\.\d) \(([^)]*)\)", text.split("=", 1)[1]):
        many = re.match(r"(\d+)C, ", words)
        rows.append((shift, many.group(1) if many else "1", words.split(", ")[-1]))
    return rows


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    faults = 0
    with open(COPY, encoding="utf-8") as f:
        copy = [(r["substance"], r["shift_ppm"], r["atoms"], r["group"]) for r in csv.DictReader(f)]
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        rows, texts = [], []
        for name, doi in RECORDS.items():
            request = urllib.request.Request("https://api.datacite.org/dois/" + doi, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r:
                a = json.load(r)["data"]["attributes"]
            if a["rightsList"][0]["rightsIdentifier"] != "cc-by-4.0":
                print("fault: another licence", doi)
                faults += 1
            text = " ".join(a["descriptions"][0]["description"].split())
            texts.append(f"{doi} {text}\n")
            rows += [(name, *row) for row in read(text)]
        source = "".join(texts).encode()
        with open(os.path.join(args[0], "descriptions.txt"), "wb") as f:
            f.write(source)
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            if hashlib.sha256(source).hexdigest() + "  descriptions.txt" not in f.read().splitlines():
                print("fault: the descriptions are not those of 2026-12-23")
                faults += 1
        with open(os.path.join(args[0], "carbon-lines.csv"), "w", newline="", encoding="utf-8") as f:
            out = csv.writer(f, lineterminator="\n")
            out.writerow(["substance", "shift_ppm", "atoms", "group"])
            out.writerows(rows)
        if rows != copy:
            print("fault: the records say", rows)
            faults += 1
    for name, text in PRINTED.items():
        want = [tuple((x + "x1").split("x")[:2]) for x in text.split()]
        have = [(s, n) for who, s, n, _ in copy if who == name]
        if want != have or sum(int(n) for _, n in have) != 10:
            print("fault:", name, have)
            faults += 1
    print(f"{len(copy)} lines of {len(RECORDS)} records")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""The masses on five labels of iron tablets: check the typed numbers against the files of DailyMed.

usage:
  python3 -I fetch.py DIR       download the five labels to DIR and look for the words, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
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
SERVICE = "https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{}.xml"
# The words of the label for each row, as they stand in its file.
WORDS = {
    "A": "202 mg of dried ferrous sulfate USP (65 mg of elemental iron)",
    "B": "equivalent to 325 mg of ferrous sulfate USP",
    "C": "324 mg of ferrous sulfate, equivalent to 65 mg of elemental iron",
    "D": "324 mg of ferrous gluconate, equivalent to 38 mg of elemental iron",
    "E": "Iron (elemental) 106 mg 589% from 325 mg ferrous fumarate",
    "F": "Dried Ferrous Sulfate 325 mg",
}
AGAIN = {"F": "325 mg (Equivalent to 65 mg of elimental IRON)"}      # with the spelling of the label

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "labels.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(rows):
    if [r["label"] for r in rows] != list(WORDS):
        fault("the rows are not A to F")
    for r in rows:
        words = WORDS[r["label"]]
        if r["salt_mg"] + " mg" not in words:
            fault(f"{r['label']}: the mass of the salt is not in the words of the label")
        if not 0 < float(r["iron_mg"]) < float(r["salt_mg"]):
            fault(f"{r['label']}: more iron than salt")
    print(f"{len(rows)} rows of {len({r['setid'] for r in rows})} labels")


def fetch(rows, out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    text, seen = {}, set()
    for r in rows:
        path = os.path.join(out, r["setid"] + ".xml")
        if not os.path.exists(path):
            request = urllib.request.Request(SERVICE.format(r["setid"]), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(3)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[r["setid"] + ".xml"] and r["setid"] not in seen:
                print(f"note: {r['setid']}.xml is not the file of 2026-12-23; the words decide")
        seen.add(r["setid"])
        with open(path, encoding="utf-8") as f:
            text[r["label"]] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))
    for label, words in [*WORDS.items(), *AGAIN.items()]:
        if words not in text[label]:
            fault(f"{label}: the label has changed, and '{words}' is not in it any more")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    rows = table()
    if args[0] != "--check":
        fetch(rows, args[0])
    check(rows)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

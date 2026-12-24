#!/usr/bin/env python3
"""The gaps of I2: check that each number of extract/gaps.csv still stands on the page that it was read from.

usage:
  python3 -I fetch.py DIR       download the two pages of LibreTexts to DIR and look for each number in their tables
  python3 -I fetch.py --check   check the file only, without the network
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
BOOKS = "https://chem.libretexts.org/Bookshelves/"
PAGES = {
    "libretextscrystalfield2022": BOOKS + "General_Chemistry/Book%3A_General_Chemistry%3A_Principles_Patterns_and_Applications_(Averill)/"
    "22%3A_The_d-Block_Elements/22.05%3A_Crystal_Field_Theory",
    "libretextslancashire2023": BOOKS + "Inorganic_Chemistry/Map%3A_Inorganic_Chemistry_(Housecroft)/20%3A_d-Block_Metal_Chemistry_-_"
    "Coordination_Complexes/20.07%3A_Electronic_Spectra_-_Absorption/20.7F%3A_Interpretation_of_Electronic_Absorption_Spectra_-_"
    "Tanabe-Sugano_Diagrams",
}


def rows():
    with open(os.path.join(HERE, "extract", "gaps.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cells(text):
    """The words of every table cell of a page, without tags and without spaces."""
    return [re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", c))) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", text, re.DOTALL)]


def look(out):
    bad = 0
    for key, url in PAGES.items():
        path = os.path.join(out, key + ".html")
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        with open(path, encoding="utf-8") as f:
            page = cells(f.read())
        for r in rows():
            if r["source"] == key and not any(c.replace(",", "").startswith(r["gap_per_cm"]) for c in page):
                bad += 1
                print(f"fault: {r['complex']}: {r['gap_per_cm']} is in no cell of {key}")
    return bad


def check():
    bad = 0
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (line.split() for line in f):
            if "/" not in name:
                continue
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    bad += 1
                    print(f"fault: {name}: the checksum differs")
    names = [r["complex"] for r in rows()]
    if len(names) != len(set(names)) or not all(2000 < int(r["gap_per_cm"]) < 50000 for r in rows()):
        bad += 1
        print("fault: a name twice, or a gap that cannot be right")
    print(f"{len(names)} gaps")
    return bad


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    bad = check()
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        bad += look(args[0])
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Shares of the two products of buta-1,3-diene and hydrogen bromide in a drawing and on a page: get both and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download both to DIR, look for the typed ratios in the page, compare the drawing, then check the files
  python3 -I fetch.py --check   check the files only, without the network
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
ROOT = "https://chem.libretexts.org/Bookshelves/Organic_Chemistry/"
PAGES = {
    "commonsbutadiene2026": "https://upload.wikimedia.org/wikipedia/commons/a/a9/Butadiene_hydrogen_bromide_addition.svg",
    "libretextswade2026": ROOT + "Map%3A_Organic_Chemistry_(Wade)_Complete_and_Semesters_I_and_II/Map%3A_Organic_Chemistry_(Wade)/"
                                 "16%3A_Conjugated_Systems_Orbital_Symmetry_and_Ultraviolet_Spectroscopy/16.04%3A_Kinetic_versus_Thermodynamic_Control",
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "shares.csv"), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def check():
    first, again = table("extract"), table("typed-again")
    if first != again:
        fault("the two typings differ")
    for book, celsius, near, far in first[1:]:
        if book not in PAGES or int(near) + int(far) != 100 or not -20 <= int(celsius) <= 60:
            fault(f"{book}, {celsius}: {near} and {far}")
    print(f"shares: {len(first) - 1} rows, typed two times")
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (line.split() for line in f):
            if "/" not in name:  # a page of the source, which stays outside and can change
                continue
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: want for want, name in (line.split() for line in f)}
    for book, url in PAGES.items():
        name = book + (".svg" if url.endswith(".svg") else ".html")
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "reader/1.0"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        if name.endswith(".svg"):  # the numbers are outlines, so only the checksum can say that nothing moved
            with open(path, "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != sums[name]:
                    fault(f"{name}: the drawing has changed, so look at its numbers again")
            continue
        with open(path, encoding="utf-8", errors="replace") as f:
            text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))
        for name, celsius, near, far in table("extract")[1:]:
            if name == book and not re.search(rf"\b{near} ?: ?{far}\b", text):
                fault(f"{book} has no ratio {near}:{far} any more ({celsius} degrees)")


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

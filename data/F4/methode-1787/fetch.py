#!/usr/bin/env python3
"""Forty old names and their new names from the list of 1787: check the typed table, and look for the names in the text of the scan.

usage:
  python3 -I fetch.py DIR       download the text of the scan to DIR, look for the names in it, then check the table
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import hashlib
import os
import re
import sys
import unicodedata
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "b2803806x_djvu.txt"
SOURCE = "https://archive.org/download/b2803806x/" + NAME
FIRST, LAST = 114, 142                 # the pages of the list from which the pairs come
# Names that the program behind the text of the scan did not read. They were read on the pictures of the pages.
UNREAD = {"Acide nitreux du commerce", "Cristaux de Vénus", "Cristaux de lune", "Liqueur fumante de Libavius", "Magnésie noire",
          "Prussiate de fer", "Sel d'Epsom", "Sel de Sedlitz"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "pairs.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def plain(text):
    """Small letters without accents. The long s of 1787 is read as f, so both become f."""
    text = "".join(ch for ch in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]+", "", text.replace("s", "f"))


def check(rows):
    if [r["number"] for r in rows] != [str(n) for n in range(1, 41)]:
        fault("the rows are not numbered 1 to 40")
    if len({r["old_name"] for r in rows}) != len(rows):
        fault("an old name stands twice in the table")
    pages = [int(r["page"]) for r in rows]
    if pages != sorted(pages) or pages[0] < FIRST or pages[-1] > LAST:
        fault("the pages are not in the order of the list")
    for r in rows:
        if r["new_name"] != r["new_name"].strip() or not r["new_name"]:
            fault(f"{r['number']}: the new name is empty or has a space at its end")
    print(f"{len(rows)} old names, {len({r['new_name'] for r in rows})} new names")


def fetch(rows, out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != want[NAME]:
        print("note: the text is not the file of 2026-12-23; the names decide")
    text = plain(raw.decode("utf-8", "replace"))
    unread = {r[k] for r in rows for k in ("old_name", "new_name") if plain(r[k]) not in text}
    for name in sorted(unread - UNREAD):
        fault(f"'{name}' is not in the text of the scan")
    print(f"{sum(r['old_name'] not in unread for r in rows)} old names and "
          f"{sum(r['new_name'] not in unread for r in rows)} new names of 40 are in the text of the scan")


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

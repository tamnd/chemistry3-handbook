"""Read the sources of the data set glucose-pairs again and check the table.

Eight pages of the English Wikipedia, read on 2026-12-24, text under CC BY-SA 4.0. The table has the eleven ways to link two rings of
D-glucose. The check makes all the ways by a rule and compares them with the table.

usage:
  python3 -I fetch.py DIR       download the pages to DIR, look for one word in each, then check
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

URL = "https://en.wikipedia.org/wiki/"
HERE = os.path.dirname(os.path.abspath(__file__))
# a word that must stand in the page
WORDS = {"Trehalose": "blood-sugar", "Kojibiose": "honey", "Sophorose": "Sophora japonica", "Nigerose": "nigeran", "Laminaribiose": "plant origin",
         "Maltose": "branch points", "Cellobiose": "cellulose", "Gentiobiose": "crocin"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def ways():
    """All pairs: the first ring gives its carbon 1, and the second takes the link at 2, 3, 4 or 6, or gives its carbon 1 too."""
    out = {(d, place) for d in ("alpha", "beta") for place in "2346"}
    return out | {(*sorted((a, b)), "1") for a in ("alpha", "beta") for b in ("alpha", "beta")}


def check():
    with open(os.path.join(HERE, "extract", "pairs.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    table = set()
    for r in rows:
        both = bool(r["second_direction"])
        table.add((*sorted((r["direction"], r["second_direction"])), "1") if both else (r["direction"], r["second_place"]))
        if (r["open_end"] == "no") != both or both != (r["second_place"] == "1"):
            fault(f"{r['pair']}: the open end does not agree with the link")
        if (r["found_in_nature"] == "yes") != bool(r["where"]):
            fault(f"{r['pair']}: found, and no place, or a place and not found")
        if r["page"] not in WORDS:
            fault(f"{r['pair']}: no page {r['page']}")
    if table != ways() or len(rows) != len(table):
        fault("the table does not have each way once")
    opened = [r for r in rows if r["open_end"] == "yes"]
    found = [r for r in rows if r["found_in_nature"] == "yes"]
    if (len(rows), len(opened), len(found)) != (11, 8, 9):
        fault("the counts are not 11, 8 and 9")
    print(f"{len(rows)} ways, {len(opened)} with an open end, {len(found)} found in nature: " + ("good" if not faults else "not good"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for page, word in WORDS.items():
        path = os.path.join(out, page + ".html")
        if not os.path.exists(path):
            request = urllib.request.Request(URL + page, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(2)
        with open(path, "rb") as f:
            text = f.read()
        if hashlib.sha256(text).hexdigest() != want.get(page + ".html"):
            print(f"note: {page}.html is not the page of 2026-12-24")
        if word not in text.decode("utf-8", "replace"):
            fault(f"{page}: the page does not have the words {word!r}")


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

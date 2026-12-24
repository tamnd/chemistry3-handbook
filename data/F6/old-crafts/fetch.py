#!/usr/bin/env python3
"""Ten sentences on old crafts, copied by hand from five pages of the English Wikipedia.

usage:
  python fetch.py --check     check the table, without the network
  python fetch.py FOLDER      get the five pages into FOLDER, and look for each sentence in them

The pages change. A page with another checksum is not the page of 2026-12-24; then the search tells which sentences still stand in it.
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = ("Zawar", "Egyptian_blue", "Bronze", "Tapputi", "Wootz_steel")
HEAD = ["number", "page", "reference", "sentence", "number_leads_to", "we_opened_the_source"]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "sentences.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pieces(sentence):
    """The words that stand in quotation marks."""
    return re.findall(r'"([^"]+)"', sentence)


def check():
    table = rows()
    if [r["number"] for r in table] != [str(n) for n in range(1, 11)]:
        fault("the sentences are not numbered from 1 to 10")
    for r in table:
        if list(r) != HEAD or not all(r.values()):
            fault(f"sentence {r['number']}: an empty cell or another head")
        if r["page"].replace(" ", "_") not in PAGES:
            fault(f"sentence {r['number']}: {r['page']} is not one of the five pages")
        if not pieces(r["sentence"]):
            fault(f"sentence {r['number']}: no words in quotation marks")
    print(f"{len(table)} sentences from {len({r['page'] for r in table})} pages")


def plain(text):
    """The words of a page without the marks of the page and without the numbers of its notes."""
    text = re.sub(r"(?s)<(style|script)\b.*?</\1>", "", text)
    text = re.sub(r"(?s)<sup\b[^>]*reference.*?</sup>", "", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("\u00a0", " ")
    return re.sub(r"\s+", " ", text)


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: value for value, name in (line.split() for line in f)}
    words = {}
    for page in PAGES:
        ask = urllib.request.Request("https://en.wikipedia.org/wiki/" + page, headers={"User-Agent": "chemistry3-handbook-fetch"})
        data = urllib.request.urlopen(ask, timeout=60).read()
        with open(os.path.join(folder, page + ".html"), "wb") as f:
            f.write(data)
        if hashlib.sha256(data).hexdigest() != sums[page + ".html"]:
            print(f"{page}: not the page of 2026-12-24")
        words[page] = plain(data.decode("utf-8"))
    for r in rows():
        for piece in pieces(r["sentence"]):
            if piece.strip(" .,") not in words[r["page"].replace(" ", "_")]:
                fault(f"sentence {r['number']}: the page does not have the words: {piece}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)

#!/usr/bin/env python3
"""The 126 names of the list of the congress of Karlsruhe of 1860, and the 45 names under the letter that called it.

usage:
  python fetch.py --check     count the names, the countries and the names that stand on both lists, without the network
  python fetch.py FOLDER      get the English page of the account of Wurtz into FOLDER, and look for all names in it
"""

import csv
import html
import os
import re
import sys
import unicodedata
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://web.lemoyne.edu/giunta/karlsruhe.html"
COUNTRIES = {
    "Germany": 56, "France": 21, "England": 17, "Austria": 7, "Russia": 7, "Switzerland": 6,
    "Sweden": 4, "Belgium": 3, "Italy": 2, "Mexico": 1, "Portugal": 1, "Spain": 1,
}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def plain(text):
    return unicodedata.normalize("NFD", text).encode("ascii", "ignore").decode().lower()


def check():
    names, signers = rows("list"), rows("signers")
    if [int(r["number"]) for r in names] != list(range(1, 127)):
        fault("the list does not run from 1 to 126")
    found = Counter(r["country_in_the_account"] for r in names)
    if found != COUNTRIES:
        fault(f"the countries are {dict(found)}")
    both = 0
    for r in signers:
        family = plain(r["name_in_the_letter"].split()[0])
        here = [n["number"] for n in names if plain(n["name_in_the_account"]).split()[-1].split(".")[-1] == family]
        if (here[0] if here else "") != r["number_on_the_list"] or bool(here) != (r["on_the_list"] == "yes"):
            fault(f"{r['name_in_the_letter']}: the list has {here}")
        both += bool(here)
    if (len(signers), both) != (45, 20):
        fault(f"{len(signers)} names under the letter, {both} on both lists")
    print(f"{len(names)} names, {len(found)} countries, {len(signers)} names under the letter, {both} on both lists")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    ask = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=60).read()
    with open(os.path.join(folder, "karlsruhe.html"), "wb") as f:
        f.write(data)
    text = plain(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", data.decode("utf-8", "replace")))))
    for r in rows("list"):
        if plain(r["name_in_the_account"]) not in text:
            fault(f"the page does not have: {r['name_in_the_account']}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)

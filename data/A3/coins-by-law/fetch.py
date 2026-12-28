#!/usr/bin/env python3
"""The mass, the size and the metals of a few coins: one law and three open pages.

usage:
  python3 -I fetch.py DIR       get the pages into DIR, look for the numbers in them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {
    "usc.html": "https://www.law.cornell.edu/uscode/text/31/5112",
    "canada.html": "https://en.wikipedia.org/wiki/Nickel_(Canadian_coin)",
    "states.html": "https://en.wikipedia.org/wiki/Nickel_(United_States_coin)",
    "euro.html": "https://en.wikipedia.org/wiki/2_euro_coin",
}
WORDS = {
    "usc.html": ["5-cent coin that is 0.835 inch in diameter", "5 grams, with respect to such coin", "75 percent copper and 25 percent nickel"],
    "canada.html": ["4.54 g", "4.6 g", "3.95 g", "99.9% nickel (1946\u20131951)", "Chrome plated steel (1951\u20131952)", "Chrome plated steel (1953\u20131954)", "75% copper, 25% nickel", "94.5% steel, 3.5% copper, 2% nickel plating", "1.76 mm"],
    "states.html": ["5.000 g", "21.21 mm", "1.95 mm"],
    "euro.html": ["8.5 g", "25.75 mm", "2.20 mm", "nickel brass, nickel, nickel brass"],
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(*name):
    with open(os.path.join(HERE, *name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def page(folder, name, url):
    """The words of a page without its tags, from DIR or from the network."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        ask = urllib.request.Request(url, headers={"User-Agent": "textbook-check/1.0"})
        with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))


def check():
    a = rows("extract", "coins.csv")
    if len(a) != 8:
        fault("coins.csv has not eight rows")
    if abs(0.835 * 25.4 - 21.21) > 0.005:
        fault("0.835 inch is not 21.21 mm")
    for r in a:
        name = f"{r['coin']}, {r['years']}"
        if not 1 < float(r["mass_g"]) < 10 or not 15 < float(r["diameter_mm"]) < 30:
            fault(f"{name}: the mass or the size is not that of a coin")
        if r["copper_percent"] and not 0 < float(r["copper_percent"]) + float(r["nickel_percent"]) <= 100:
            fault(f"{name}: the shares of the metals do not fit")


def look(folder):
    for name, url in PAGES.items():
        text = page(folder, name, url)
        for said in WORDS[name]:
            if said not in text:
                fault(f"{name}: {said} is not in the page")


if len(sys.argv) != 2:
    sys.exit(__doc__)
if sys.argv[1] != "--check":
    look(sys.argv[1])
check()
print("faults:", len(faults))
sys.exit(bool(faults))

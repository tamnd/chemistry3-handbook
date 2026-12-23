#!/usr/bin/env python3
"""Caffeine in cups: seven servings of the EFSA page, and the measured coffees of a study from Poland.

usage:
  python3 -I fetch.py DIR       get the two sources into DIR, look for the numbers in them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "efsa-caffeine.html": "https://www.efsa.europa.eu/en/topics/topic/caffeine",
    "PMC11314177.xml": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11314177/fullTextXML",
}
DRINKS = ("espresso", "latte", "cappuccino", "americano")
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    if len(table("servings.csv")) != 7:
        fault("the EFSA table has not seven servings")
    rows = table("outlets.csv")
    for r in rows:
        low, mean, high = (float(r[k]) for k in ("low_mg", "mean_mg", "high_mg"))
        if not low <= mean <= high or r["drink"] not in DRINKS:
            fault(f"outlet {r['outlet']}, {r['drink']}: the mean is not between the lowest and the highest cup")
    for r in table("classes.csv"):
        counts = [int(r[k]) for k in ("below_75_mg", "from_75_to_200_mg", "above_200_mg")]
        if sum(counts) != int(r["cups"]):
            fault(f"{r['drink']}: the three classes do not add up to {r['cups']} cups")
        top = [float(x["high_mg"]) for x in rows if x["drink"] == r["drink"]]
        if top and (max(top) > 200) != (counts[2] > 0):
            fault(f"{r['drink']}: the highest cup and the class above 200 mg do not agree")
    espresso = [r for r in rows if r["drink"] == "espresso"]
    low, high = min(float(r["low_mg"]) for r in espresso), max(float(r["high_mg"]) for r in espresso)
    print(f"{len(rows)} lines of 13 outlets; espresso from {low:g} to {high:g} mg in one serving")


def words(path):
    with open(path, encoding="utf-8") as f:
        text = html.unescape(re.sub(r"<[^>]*>", " ", f.read()))
    return re.sub(r"\s+", " ", text.replace("\u2013", "-").replace("\u00b1", "+-"))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(10)
    page = words(os.path.join(out, "efsa-caffeine.html")).lower()
    for r in table("servings.csv"):
        if not re.search(rf"\({r['amount']} ?{r['unit'].lower()}\)\W+{r['caffeine_mg']} ?mg", page):
            fault(f"the EFSA page has no line for {r['serving']}")
    paper = words(os.path.join(out, "PMC11314177.xml"))
    for r in table("outlets.csv"):
        line = rf"{re.escape(r['mean_mg'])} \+- {re.escape(r['sd_mg'])}[^()]*\( ?{re.escape(r['low_mg'])}-{re.escape(r['high_mg'])} ?\)"
        if not re.search(line, paper):
            fault(f"the paper has no entry for outlet {r['outlet']}, {r['drink']}")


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

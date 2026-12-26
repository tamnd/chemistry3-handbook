#!/usr/bin/env python3
"""Caffeine in cups of tea: the numbers that the text of one paper gives, and the limits of its method.

usage:
  python3 -I fetch.py DIR       get the page into DIR, look for the numbers in it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://www.mdpi.com/2304-8158/14/13/2313"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(*name):
    with open(os.path.join(HERE, *name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    a, b = rows("extract", "cups.csv"), rows("typed-again", "cups.csv")
    if a != b:
        fault("the two typings of cups.csv differ")
    if len(a) != 8:
        fault("cups.csv has not eight rows")
    for r in a:
        if not 0 < float(r["standard_error_mg"]) < float(r["caffeine_mg_in_200_ml"]):
            fault(f"{r['tea']}: the standard error is not between 0 and the mean")
    m = {r["what"]: float(r["value"]) for r in rows("extract", "method.csv")}
    if not m["limit of detection"] < m["limit of quantification"]:
        fault("the limit of detection is not below the limit of quantification")


def look(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "tea.html")
    if not os.path.exists(path):
        ask = urllib.request.Request(PAGE, headers={"User-Agent": "textbook-check/1.0"})
        with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", f.read())))
    for r in rows("extract", "cups.csv"):
        if f"{r['caffeine_mg_in_200_ml']} ± {r['standard_error_mg']}" not in text:
            fault(f"{r['tea']} at {r['temperature_c']} °C is not in the page")
    for r in rows("extract", "method.csv"):
        if r["value"] not in text:
            fault(f"{r['what']} is not in the page")


if len(sys.argv) != 2:
    sys.exit(__doc__)
if sys.argv[1] != "--check":
    look(sys.argv[1])
check()
print("faults:", len(faults))
sys.exit(bool(faults))

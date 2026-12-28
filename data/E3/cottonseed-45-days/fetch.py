#!/usr/bin/env python3
"""Oils in warm air: get the two papers, look for the numbers of the tables in them, and check the tables.

usage:
  python3 -I fetch.py DIR       download the two papers to DIR, compare the numbers with them, then check the tables
  python3 -I fetch.py --check   check the tables only, without the network
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPERS = {"two-oils": ("two-oils.html", "https://www.mdpi.com/2304-8158/15/10/1680"),
          "walnut": ("PMC9031923.xml", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9031923/fullTextXML")}
faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def words(folder):
    for name, (file, address) in PAPERS.items():
        request = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=90) as page:
            raw = page.read()
        with open(os.path.join(folder, file), "wb") as f:
            f.write(raw)
        text = re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", raw.decode("utf-8"))))
        for row in table(name):
            if name == "walnut":
                some = [f"−{row[k]}(" for k in ("first_rate", "second_rate") if row[k]]
            else:
                some = [f"{row[k]}±{row[k + '_sd']}" for k in row if k + "_sd" in row]
            for w in some:
                if w not in text:
                    faults.append(f"{name}: {w} is not in the text")
        time.sleep(2)


def check():
    if [len(table(n)) for n in ("two-oils", "tocopherol", "walnut")] != [6, 6, 12]:
        faults.append("a table has not its six, six and twelve rows")
    t = table("tocopherol")
    lost = (float(t[0]["alpha_crude"]) - float(t[-1]["alpha_crude"])) / 430.7 + (float(t[0]["gamma_crude"]) - float(t[-1]["gamma_crude"])) / 416.7
    print(f"tocopherol lost in the crude oil in 45 days: {lost:.2f} mmol/kg")
    if abs(lost - 2.25) > 0.02:
        faults.append("the lost tocopherol is not the one of the chapter")
    for r in table("walnut"):
        if r["second_rate"]:
            print(f"{r['temperature']} °C, {r['oil']}, {r['group']}: the second stage is {float(r['second_rate']) / float(r['first_rate']):.1f} times as fast as the first")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        os.makedirs(sys.argv[1], exist_ok=True)
        words(sys.argv[1])
    check()
    for f in faults:
        print("fault:", f)
    print("no fault" if not faults else f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Heats of formation of four gases at 298 K for Chapter 11 of volume P9: read the pages of the NIST Chemistry WebBook, and check.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the four pages into FOLDER (or read them, if they are there), write extract/heats.csv, and
                            check the numbers. Five seconds between two pages.
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "extract", "heats.csv")
PAGE = "https://webbook.nist.gov/cgi/cbook.cgi?ID={}&Units=SI&Mask=7"
PAGES = {"ethene": "C74851", "1,3-butadiene": "C106990", "cyclobutene": "C822355", "cyclobutane": "C287230"}
HEAD = ("molecule", "quantity", "value_kJ_mol", "error_kJ_mol", "reference")


def rows_of(text):
    """The cells of each line of the tables on a page."""
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.DOTALL):
        yield row, [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", "", c))).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.DOTALL)]


def values(text, quantity):
    for _, cells in rows_of(text):
        if len(cells) > 4 and cells[0] == quantity and cells[2] == "kJ/mol":
            value, _, error = cells[1].partition("±")
            yield value.strip().rstrip("."), error.strip().rstrip("."), (cells[5].split(";")[0] if cells[4] == "N/A" else cells[4])


def burnt(text):
    """The heat of formation that the WebBook computes from a heat of combustion of the liquid."""
    for row, _ in rows_of(text):
        plain = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", row)))
        if "Δ c H° liquid" in plain and (found := re.search(r"Δ f Hº liquid = (-?[\d.]+) kJ/mol", plain)):
            yield found[1].rstrip("."), "", html.unescape(re.search(r"</td><td[^>]*><a href=\"#ref[^>]*>(.*?)</a>", row)[1])


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    out = []
    for name, number in PAGES.items():
        path = os.path.join(folder, number + ".html")
        if not os.path.exists(path):
            request = urllib.request.Request(PAGE.format(number), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(5)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if name != "cyclobutane":
            out += [(name, "formation of the gas", *v) for v in values(text, "ΔfH°gas")]
            continue
        out += [(name, "formation of the liquid", *v) for v in burnt(text)]
        out += [(name, "vaporization", *v) for v in values(text, "ΔvapH°")]
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows([HEAD, *out])


def check():
    with open(FILE, newline="", encoding="utf-8") as f:
        got = list(csv.DictReader(f))

    def take(name, quantity="formation of the gas"):
        return [float(r["value_kJ_mol"]) for r in got if r["molecule"] == name and r["quantity"] == quantity]

    def middle(low, high):
        return (low + high) / 2

    ethene, diene, ring = take("ethene"), take("1,3-butadiene"), take("cyclobutene")
    liquid, steam = take("cyclobutane", "formation of the liquid"), take("cyclobutane", "vaporization")
    low, high = min(liquid) + min(steam), max(liquid) + max(steam)
    square = round(middle(low, high), 1)
    print(f"cyclobutane as a gas: from {low:.1f} to {high:.1f}, middle {square} kJ/mol")
    join = square - 2 * middle(min(ethene), max(ethene))
    opens = middle(min(diene), max(diene)) - ring[0]
    print(f"two ethene to cyclobutane: {join:.1f} kJ/mol")
    print(f"cyclobutene to butadiene: {opens:.1f} kJ/mol, from {min(diene) - ring[0]:.1f} to {max(diene) - ring[0]:.1f}")
    if (square, round(join), round(opens)) != (26.6, -78, -47):
        print("fault: a number is not the number of the book")
        return 1
    return 0


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    return check()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

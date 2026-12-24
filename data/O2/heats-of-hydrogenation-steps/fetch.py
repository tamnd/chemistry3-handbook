#!/usr/bin/env python3
"""Heats of hydrogenation of rings with one, two, three and four double bonds, and heats of formation of six gases, for Chapter 9 of volume O2:
read the pages of the NIST Chemistry WebBook, and check the numbers of the chapter.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the pages into FOLDER (or read them, if they are there), write the two files of extract/ from them,
                            and check the numbers. Five seconds between two pages.
"""

import csv
import html
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = os.path.join(HERE, "extract", "hydrogenation.csv")
FORMED = os.path.join(HERE, "extract", "formation.csv")
BASE = "https://webbook.nist.gov/cgi/cbook.cgi?"
REACTIONS = {
    "cyclohexane": "ID=C110827&Units=SI&Mask=8", "cyclohexene-to-cyclohexane": "ID=C110838%2BC1333740%3DC110827&IDType=Reac&Units=SI&Type=HREACT",
    "cycloheptane": "ID=C291645&Units=SI&Mask=8", "cyclooctane": "ID=C292648&Units=SI&Mask=8", "hexane": "ID=C110543&Units=SI&Mask=8"}
ONE_REACTION = {"cyclohexene-to-cyclohexane": ("Cyclohexane", "Cyclohexene", 1)}      # a page with the values of one reaction does not name it in the same way
STARTS = {
    "Cyclohexene", "1,3-Cyclohexadiene", "Benzene", "Cycloheptene", "1,3-Cycloheptadiene", "1,3,5-Cycloheptatriene", "Cyclooctene, (Z)-", "1,3-Cyclooctadiene, (Z,Z)-", "1,5-Cyclooctadiene",
    "1,3,5,7-Cyclooctatetraene", "1,3,5-Hexatriene, (E)-", "1,3,5-Hexatriene, (Z)-"}
GASES = {"benzene": 71432, "cyclohexane": 110827, "cyclohexene": 110838, "cyclohexa-1-3-diene": 592574, "naphthalene": 91203, "trans-decalin": 493027}
STEPS_HEAD = ("product", "start", "hydrogen", "value_kJ_mol", "error_kJ_mol", "printed_first_kJ_mol", "reference", "comment")
FORMED_HEAD = ("molecule", "value_kJ_mol", "error_kJ_mol", "method", "reference")

# What the chapter uses: name in the text -> (start and hydrogen of the row, a part of the reference, value, error).
USED = {
    "cyclohexene": ("Cyclohexene", 1, "1936", 118.6, 0.42), "cyclohexa-1,3-diene": ("1,3-Cyclohexadiene", 2, "1936", 229.6, 0.42), "benzene": ("Benzene", 3, "1936", 205.3, 0.63),
    "cyclooctene": ("Cyclooctene, (Z)-", 1, "1957", 96.1, 0.4), "cycloocta-1,3-diene": ("1,3-Cyclooctadiene, (Z,Z)-", 2, "1973", 204.8, 0.3),
    "cycloocta-1,5-diene": ("1,5-Cyclooctadiene", 2, "1973", 224.6, 0.08), "cyclooctatetraene": ("1,3,5,7-Cyclooctatetraene", 4, "1957", 409.9, 0.2),
    "cycloheptene": ("Cycloheptene", 1, "1939", 108.9, 0.63), "cyclohepta-1,3-diene": ("1,3-Cycloheptadiene", 2, "1939", 212.4, 0.63),
    "cycloheptatriene": ("1,3,5-Cycloheptatriene", 3, "1939", 301.7, 1.3), "hexatriene": ("1,3,5-Hexatriene, (E)-", 3, "1973", 332.3, 0.92)}
FIRST = {"cyclohexene": 119.6, "cyclohexa-1,3-diene": 231.7, "benzene": 208.4}      # what the authors printed in 1936
GAS = {
    "benzene": (82.9, 0.9, "Roux"), "cyclohexane": (-123.1, 0.79, "1946"), "cyclohexene": (-4.32, 0.98, "Steele"), "cyclohexa-1-3-diene": (104.58, 0.63, "Steele"),
    "naphthalene": (150.0, 10.0, "Average"), "trans-decalin": (-182.2, 2.3, "Speros")}


def rows_of(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    faults = []
    steps, gases = rows_of(STEPS), rows_of(FORMED)
    for name, (start, n, year, value, error) in USED.items():
        found = [r for r in steps if r["start"] == start and int(r["hydrogen"]) == n and year in r["reference"] and float(r["value_kJ_mol"]) == -value and float(r["error_kJ_mol"] or 0) == error]
        if not found:
            faults.append(f"{name} with {value} kJ/mol is not in the file")
        elif name in FIRST and float(found[0]["printed_first_kJ_mol"]) != -FIRST[name]:
            faults.append(f"{name}: the first print is {found[0]['printed_first_kJ_mol']}")
    for name, (value, error, source) in GAS.items():
        if not any(r["molecule"] == name and float(r["value_kJ_mol"]) == value and float(r["error_kJ_mol"]) == error and source in r["reference"] for r in gases):
            faults.append(f"{name} with {value} kJ/mol is not in the file of the heats of formation")
    heat = {k: v[3] for k, v in USED.items()}
    fire = lambda a, b="cyclohexane": GAS[a][0] - GAS[b][0]  # noqa: E731
    printed = {
        "gap against cyclohexene": (3 * heat["cyclohexene"] - heat["benzene"], 150.5), "gap against cyclohexa-1,3-diene": (1.5 * heat["cyclohexa-1,3-diene"] - heat["benzene"], 139.1),
        "gap against hexatriene": (heat["hexatriene"] - heat["benzene"], 127.0), "error of the gap": (math.hypot(3 * 0.42, 0.63), 1.4),
        "gap from the first print": (3 * FIRST["cyclohexene"] - FIRST["benzene"], 150.4), "gap from the heats of formation": (3 * fire("cyclohexene") - fire("benzene"), 150.3),
        "first step of benzene": (GAS["cyclohexa-1-3-diene"][0] - GAS["benzene"][0], 21.7), "second step": (GAS["cyclohexene"][0] - GAS["cyclohexa-1-3-diene"][0], -108.9),
        "third step": (GAS["cyclohexane"][0] - GAS["cyclohexene"][0], -118.8), "naphthalene": (fire("naphthalene", "trans-decalin"), 332.2),
        "gap of naphthalene": (5 * fire("cyclohexene") - fire("naphthalene", "trans-decalin"), 261.7)}
    for name, (value, text) in printed.items():
        print(f"{name}: {value:.2f}")
        if abs(value - text) > 0.051:
            faults.append(f"{name}: the chapter prints {text}")
    for f in faults:
        print("fault:", f)
    print(f"{len(steps)} reactions, {len(gases)} heats of formation, {len(faults)} faults")
    return len(faults)


def page(folder, name, query):
    path = os.path.join(folder, name + ".html")
    if not os.path.exists(path):
        request = urllib.request.Request(BASE + query, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)
    with open(path, encoding="utf-8") as f:
        return f.read()


def plain(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", "", text))).strip()


def number(text):
    value, _, error = text.partition("±")
    return value.strip().rstrip("."), error.strip().rstrip(".")


def reactions(text, one=None):
    """The rows of the reactions of STARTS with hydrogen on a page, measured with a calorimeter (method Chyd)."""
    for block in [text] if one else re.split(r'(?=<p class="mixture">)', text)[1:]:
        if one:
            product, start, hydrogen = one
        else:
            sides = re.search(r'<p class="mixture">(.*?)</p>', block, re.S).group(1).split('<span class="punct"> = </span>')
            parts = {html.unescape(name): int(n or 1) for n, name in re.findall(r'(?:<span class="qunatity">(\d+)</span>)?<span title="([^"]+)">', sides[0])}
            product = html.unescape(re.search(r'<span title="([^"]+)">', sides[-1]).group(1))
            hydrogen, start = parts.pop("Hydrogen", 0), next(iter(parts), "")
            if not hydrogen or len(parts) != 1 or parts[start] != 1 or start not in STARTS:
                continue
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", block, re.S):
            cells = [plain(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
            if "Chyd" in cells:
                k = cells.index("Chyd")
                value = cells[k - 1] if cells[k - 1] != "kJ/mol" else cells[k - 2]
                comment = re.sub(r"\s*;\s*[A-Z]{3}$", "", cells[k + 2])
                first = re.search(r"Original value = (-?[\d.]+)", comment)
                yield (product, start, hydrogen, *number(value), first.group(1).rstrip(".") if first else "", cells[k + 1], comment)


def formation(text):
    """The rows of the heat of formation of the gas: value, error, method and reference."""
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S):
        cells = [plain(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        if len(cells) > 5 and cells[0] == "ΔfH°gas" and cells[2] == "kJ/mol":
            yield *number(cells[1]), cells[3], (cells[5].split(";")[0] if cells[4] == "N/A" else cells[4])


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    steps = sorted({r for name, query in REACTIONS.items() for r in reactions(page(folder, name, query), ONE_REACTION.get(name))}, key=lambda r: (r[0], r[2], r[1], r[6], r[7]))
    gases = [(name, *row) for name, cas in GASES.items() for row in formation(page(folder, name + "-gas", f"ID=C{cas}&Units=SI&Mask=1"))]
    for path, head, body in ((STEPS, STEPS_HEAD, steps), (FORMED, FORMED_HEAD, gases)):
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([head, *body])


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""The table of hydrogen lines in Balmer's paper of 1885: get the web page, and check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FILE      get the web page into FILE (or read it, if it is there), write extract/lines.csv and
                            extract/basic-length.csv from it, and check the numbers
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://web.lemoyne.edu/giunta/balmer.html"
OBSERVERS = ("Van der Willigen", "Ångström", "Mendenhall", "Mascart", "Ditscheiner", "Huggins", "Vogel")
SEEN = {"Van d. Willigen": "Van der Willigen"}
MISPRINT = {("Vogel", 11): ("6769", "3769")}     # the web page keeps it and names it a misprint
FORMULA = {3: 6562.08, 4: 4860.8, 5: 4340.0, 6: 4101.3, 7: 3969.65, 8: 3888.64, 9: 3834.98, 10: 3797.5, 11: 3770.2}
OFF = {"Huggins": 0.01, "Vogel": 0.12}           # his means of these two are not the plain means of the printed lines
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def part(m):
    return m * m / (m * m - 4)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    lines, means = rows("lines.csv"), {r["observer"]: float(r["h_1e-7mm"]) for r in rows("basic-length.csv")}
    if len(lines) != 29 or tuple(means) != OBSERVERS:
        fault(f"{len(lines)} lines and {len(means)} observers; the table has 29 and 7")
    for who, mean in means.items():
        h = [float(r["wavelength_1e-7mm"]) / part(int(r["m"])) for r in lines
             if r["observer"] == who and r["element"] == "H"]
        ours = sum(h) / len(h)
        if abs(ours - mean) > OFF.get(who, 0.002):
            fault(f"{who}: the lines give {ours:.3f}, and the table has {mean}")
        print(f"{who}: {len(h)} lines, mean {ours:.3f}, printed {mean:.3f}, from {min(h):.2f} to {max(h):.2f}")
    for m, w in FORMULA.items():
        if abs(3645.6 * part(m) - w) > 0.05:
            fault(f"m = {m}: the formula gives {3645.6 * part(m):.2f}, and the table has {w}")


def cells(page):
    """The rows of the first table with a border, as lists of plain text."""
    table = page[page.index("<TABLE Border=1>"):]
    table = table[:table.index("</TABLE>")]
    out = []
    for row in table.split("<TR>")[1:]:
        got = []
        for cell in row.split("<TD")[1:]:
            attributes, text = cell.split(">", 1)
            text = re.sub(r"<A HREF.*?</A>", "", text)
            text = html.unescape(re.sub(r"<[^>]*>", "", text)).strip()
            span = re.search(r"COLSPAN=(\d)", attributes)
            got += [text] + [""] * (int(span[1]) - 1 if span else 0)
        out.append(got)
    return out


def write(page):
    lines, means = [], []
    for row in cells(page):
        who = SEEN.get(row[0], row[0]) if row else ""
        if who not in OBSERVERS:
            continue
        for m, text in enumerate(row[1:10], 3):
            if (who, m) in MISPRINT:
                seen, right = MISPRINT[who, m]
                text = right if text == seen else text
            if re.fullmatch(r"\d+(\.\d+)?", text):
                lines.append((who, "H", m, text))
            elif found := re.search(r"HI = (\d+\.\d+)", text):
                lines.append((who, "Ca", "", found[1]))
        means.append((who, row[10].removeprefix("h = ")))
    for name, head, body in (("lines.csv", ("observer", "element", "m", "wavelength_1e-7mm"), lines),
                             ("basic-length.csv", ("observer", "h_1e-7mm"), means)):
        with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([head, *body])


def fetch(path):
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        page = f.read()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if hashlib.sha256(page).hexdigest() != want["balmer.html"]:
        fault("the web page is not the file that was read for this data set; compare the numbers by eye")
    write(page.decode("latin-1").replace("\r", "\n"))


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

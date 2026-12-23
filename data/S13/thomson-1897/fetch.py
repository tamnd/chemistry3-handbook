#!/usr/bin/env python3
"""The three tables of Thomson's paper "Cathode Rays" of 1897: get the web page, and check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FILE      get the web page into FILE (or read it, if it is there), write the files of extract/ from
                            it, and check the numbers
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://web.lemoyne.edu/giunta/thomson1897.html"
HEAT = ("tube", "gas", "heat_per_charge", "bend", "mass_per_charge_1e-7", "speed_cm_s")
PLATES = ("gas", "cathode", "shift", "path", "magnet", "plates", "length_cm", "mass_per_charge_1e-7", "speed_cm_s")
VOLTS = ("cathode", "volts")
COUNTS = {"heat.csv": 26, "plates.csv": 7, "volts.csv": 5}
MEANS = {("1", "Air"): 0.40, ("1", "Hydrogen"): 0.42, ("1", "Carbonic acid"): 0.4,      # the means that the paper prints
         ("2", "Air"): 0.52, ("2", "Hydrogen"): 0.50, ("2", "Carbonic acid"): 0.54}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mean(numbers):
    return sum(numbers) / len(numbers)


def check():
    heat, plates = rows("heat.csv"), rows("plates.csv")
    for name, n in COUNTS.items():
        if len(rows(name)) != n:
            fault(f"{name} has {len(rows(name))} rows, and the paper has {n}")
    for (tube, gas), printed in MEANS.items():
        ours = mean([float(r[HEAT[4]]) for r in heat if (r["tube"], r["gas"]) == (tube, gas)])
        if abs(ours - printed) > (0.021 if (tube, gas) == ("1", "Air") else 0.013):      # his 0.40 is not the plain mean
            fault(f"tube {tube}, {gas}: the mean is {ours:.3f}, and the paper has {printed}")
        print(f"tube {tube}, {gas}: mean {ours:.3f}, printed {printed:.2f}")
    for k, r in enumerate(heat, 1):             # m/e = I^2 / (2 W/Q)
        ours, printed = float(r["bend"]) ** 2 / (2 * float(r["heat_per_charge"])) * 1e7, float(r[HEAT[4]])
        if abs(ours / printed - 1) > 0.12:
            print(f"note: heat.csv, row {k}: W/Q and I give {ours:.3f}, and the paper has {printed}")
    for k, r in enumerate(plates, 1):           # m/e = H^2 l / (F theta)
        angle = float(r["shift"]) / float(r["path"])
        ours = float(r["magnet"]) ** 2 * float(r["length_cm"]) / (float(r["plates"]) * angle) * 1e7
        if abs(ours - float(r[PLATES[7]])) > 0.09:
            print(f"note: plates.csv, row {k}: the field, the magnet and the angle give {ours:.2f}, and the paper has {r[PLATES[7]]}")
    first, second = [float(r[HEAT[4]]) for r in heat], [float(r[PLATES[7]]) for r in plates]
    print(f"heat: mean {mean(first):.3f} of {len(first)}; plates: mean {mean(second):.3f} of {len(second)}")


def cells(page, number):
    """The rows of a table of the page, as lists of plain text."""
    table = page[page.index(f'<TABLE ID="{number}"'):]
    table = table[:table.index("</TABLE>")].replace("[sic-CJG]", "")      # a mark of the web page, not of the paper
    return [[html.unescape(re.sub(r"<[^>]*>", "", x)).strip() for x in re.split(r"<T[DH][^>]*>", row)[1:]]
            for row in table.split("<TR>")[1:]]


def number(text):
    """4.6x1011 of the page is 4.6e11; the page writes the exponent as a raised number."""
    m = re.fullmatch(r"(\d*\.?\d*)x10(-?\d+)", text)
    return f"{float(m[1]):g}e{int(m[2])}" if m else text


def sevenths(text):
    return f"{float(text.removesuffix('x10-7')):g}"


def write(page):
    heat, tube = [], ""
    for row in cells(page, 1)[1:]:
        title = re.search(r"Tube (\d)", " ".join(row))
        if title:
            tube = title[1]
        elif len(row) == 5:
            heat.append((tube, row[0], number(row[1]), row[2], sevenths(row[3]), number(row[4])))
    plates = []
    for k, row in enumerate(cells(page, 2)[1:]):
        shift, path = row[1].split("/")
        plates.append((row[0].capitalize(), "aluminium" if k < 5 else "platinum", shift, path, row[2], number(row[3]),
                       row[4], sevenths(row[5]), number(row[6])))
    volts = [(row[0].lower(), re.match(r"\d+", row[1])[0]) for row in cells(page, 3)[1:]]
    for name, head, body in (("heat.csv", HEAT, heat), ("plates.csv", PLATES, plates), ("volts.csv", VOLTS, volts)):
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
    if hashlib.sha256(page).hexdigest() != want["thomson1897.html"]:
        fault("the web page is not the file that was read for this data set; compare the numbers by eye")
    write(page.decode("latin-1"))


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

#!/usr/bin/env python3
"""Joule's experiments of 1850 on the friction of water: check the numbers, and compare them with the scanned page.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the text of the scan into FOLDER, and look for the numbers of extract/ in it as well

The table in the paper has 80 rows: 40 with the paddle wheel in motion and 40 with the wheel at rest. Each row prints the difference
to the air and the gain of temperature too. extract/water.csv does not have these two columns, because they follow from the others,
and their means test the typing.
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TEXT = "scientificpapers01joul_djvu.txt"
URL = "https://archive.org/download/scientificpapers01joul/" + TEXT
# The last lines of Table I: the fall in inches, then the gain and the difference to the air in °F.
FALL, GAIN, REST, DIFF, DIFF_REST = 1260.248, 0.575250, 0.012975, -0.305075, -0.322950
ROOM = 0.04654                       # °F lost for each °F above the air, from the paper
WATER = 93229.7 + 2430.2 + 1810.3    # grains: the water, then the copper and the brass counted as water
LEAD, RISE = 403315.0, 0.563209      # grains after the friction of the pulleys, and the corrected rise in °F
HEIGHT, STRING = 1260.096, 16.928    # the corrected fall in inches, and the work of the string in foot-pounds
GRAIN, INCH, FOOT_POUND = 0.06479891, 0.0254, 1.3558179483
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(name, value, want, tolerance):
    if abs(value - want) > tolerance:
        fault(f"{name} is {value:.6f}, and the paper has {want}")


def check():
    rows = [{k: float(v) for k, v in r.items()} for r in read("water.csv")]
    if [r["experiment"] for r in rows] != list(range(1, 41)):
        fault("the rows are not the experiments 1 to 40")

    def mean(f):
        return sum(f(r) for r in rows) / len(rows)

    near("the mean fall", mean(lambda r: r["fall_in"]), FALL, 0.001)
    near("the mean gain", mean(lambda r: r["end_F"] - r["start_F"]), GAIN, 2e-6)
    near("the mean gain at rest", mean(lambda r: r["rest_end_F"] - r["rest_start_F"]), REST, 2e-6)
    # the paper rounds each half of a thousandth of a degree, and we do not
    near("the mean difference to the air", mean(lambda r: (r["start_F"] + r["end_F"]) / 2 - r["air_F"]), DIFF, 5e-4)
    near("the same at rest", mean(lambda r: (r["rest_start_F"] + r["rest_end_F"]) / 2 - r["rest_air_F"]), DIFF_REST, 5e-4)
    rise = [r["end_F"] - r["start_F"] + ROOM * ((r["start_F"] + r["end_F"]) / 2 - r["air_F"]) - REST - ROOM * DIFF_REST for r in rows]
    middle = sum(rise) / 40
    spread = (sum((x - middle) ** 2 for x in rise) / 39) ** 0.5
    print(f"40 experiments; corrected for the room the rise is {middle:.4f} °F, from {min(rise):.3f} to {max(rise):.3f}, "
          f"with a standard deviation of {spread:.4f}")
    pounds = WATER / 7000 * RISE
    work = LEAD / 7000 * HEIGHT / 12 + STRING
    print(f"work {work:.2f} foot-pounds, heat for {pounds:.5f} pounds of water by 1 °F: {work / pounds:.2f} foot-pounds")
    near("the result of the first series", work / pounds, 773.64, 0.02)
    joules, grams, kelvin = work * FOOT_POUND, WATER * GRAIN, RISE / 1.8
    print(f"in SI: {joules:.0f} J into {grams:.0f} g of water by {kelvin:.4f} K, or {joules / grams / kelvin:.3f} J/(g K)")
    series = read("five-series.csv")
    if len(series) != 5 or any(not 0.9 < float(r["in_air_ft_lb"]) - float(r["in_vacuo_ft_lb"]) < 1.0 for r in series):
        fault("five-series.csv is not right")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, TEXT)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != want[TEXT]:
        fault(f"{TEXT} is not the file that was read for this data set")
    words = data.decode("utf-8", "replace")
    part = words[words.index("1st  Series  of  Experiments"):words.index("2nd  Series  of  Experiments")]
    found = {re.sub(r"\D", "", s) for s in re.findall(r"\d[\d'\-.*,: ]*\d", part)}
    numbers = [v for r in read("water.csv") for k, v in r.items() if k != "experiment"]
    seen = sum(v.replace(".", "") in found for v in numbers)
    print(f"{seen} of {len(numbers)} numbers stand in the text of the scan as they are; the others have a wrong sign or a gap there")
    if seen < 0.8 * len(numbers):
        fault("too few of the numbers are in the text")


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

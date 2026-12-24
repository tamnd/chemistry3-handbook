#!/usr/bin/env python3
"""Numbers of Lavoisier on the red powder, the iron calx and the ice machine, and five gases of today.

usage:
  python fetch.py --check     compute the densities again and check the three tables, without the network
  python fetch.py FOLDER      get the English book of 1790 and the paper of 1775 into FOLDER, and look for the numbers in them

The French book of 1789 is a scan. Its pages were read by eye, and this program does not read them.
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {
    "elements-1790.txt": "https://www.gutenberg.org/cache/epub/30775/pg30775.txt",
    "giunta-lavoisier.html": "https://web.lemoyne.edu/giunta/lavoisier.html",
}
# the words in the two English texts that hold the numbers of the tables
WORDS = {
    "elements-1790.txt": (
        "I took the 45 grains of red matter",
        "41-1/2 grains of running mercury",
        "7 or 8 cubical inches of",
        "135 or 136 grains of ethiops",
        "exactly 70 cubical inches",
        "One pound of phosphorus melted 100 libs. of ice",
        "One pound of charcoal melted 96 libs. 8 oz.",
        "One pound of hydrogen gas melted 295 libs. 9 oz. 3-1/2 gros",
        "one lib. of charcoal melted 96 libs. 6 oz. of ice",
    ),
    "giunta-lavoisier.html": ("7 gros and 18 grains of fluid mercury", "the 78 cubic pouces of air"),
}
GAS = 8.314462618  # J/(mol K)
PRESSURE = 101325  # Pa
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    gases = rows("five-gases")
    for r in gases:
        for celsius, cell in ((20, "density_at_20_C_g_per_L"), (12.5, "density_at_12.5_C_g_per_L")):
            value = PRESSURE * float(r["molar_mass_g_per_mol"]) / (GAS * (273.15 + celsius)) / 1000
            if f"{value:.2f}" != r[cell]:
                fault(f"{r['gas']} at {celsius} degrees: the table has {r[cell]}, the law of the ideal gas gives {value:.3f}")
    experiments = rows("three-experiments")
    if [r["experiment"] for r in experiments] != ["A", "B", "C"]:
        fault("the experiments are not A, B and C")
    for r in experiments:
        if not all(r.values()):
            fault(f"experiment {r['experiment']}: an empty cell")
        if not float(r["heavier_grains"]) > float(r["lighter_grains"]) > 0:
            fault(f"experiment {r['experiment']}: the lighter solid is not the lighter one")
        if not float(r["gas_high_cubic_inches"]) >= float(r["gas_low_cubic_inches"]) > 0:
            fault(f"experiment {r['experiment']}: the two volumes stand the wrong way round")
    # 7 gros and 18 grains, with 72 grains in a gros and 576 grains in an ounce
    if float(experiments[1]["lighter_grains"]) != 7 * 72 + 18 or float(experiments[1]["heavier_grains"]) != 8 * 72:
        fault("experiment B: the grains do not fit the ounce and the 7 gros and 18 grains")
    heats = rows("heats-from-ice")
    # the table has pounds, ounces and gros; the English book of 1790 has the same values as decimals of a pound too
    decimals = {"charcoal": 96.5, "phosphorus": 100.0, "hydrogen": 295.5895}
    for r in heats:
        pounds = float(r["ice_pounds"]) + float(r["ice_ounces"]) / 16 + float(r["ice_gros"]) / 128 + float(r["ice_grains"]) / 9216
        if abs(pounds - decimals[r["fuel"]]) > 0.0006:
            fault(f"{r['fuel']}: {pounds:.4f} pounds of ice, and not {decimals[r['fuel']]}")
    print(f"{len(gases)} gases, {len(experiments)} experiments, {len(heats)} fuels")


def plain(text):
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("\u00a0", " ")
    return re.sub(r"\s+", " ", text)


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: value for value, name in (line.split() for line in f)}
    for name, address in PAGES.items():
        ask = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
        data = urllib.request.urlopen(ask, timeout=60).read()
        with open(os.path.join(folder, name), "wb") as f:
            f.write(data)
        if hashlib.sha256(data).hexdigest() != sums[name]:
            print(f"{name}: not the text of 2026-12-24")
        text = plain(data.decode("utf-8", "replace"))
        for words in WORDS[name]:
            if words not in text:
                fault(f"{name} does not have the words: {words}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)

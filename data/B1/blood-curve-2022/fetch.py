"""Fetch the source of the data set blood-curve-2022 and check the numbers.

S. Woyke, H. Brugger, M. Ströhle, T. Haller, H. Gatterer, T. Dal Cappello and G. Strapazzon, "Effects of carbon dioxide and temperature
on the oxygen-hemoglobin dissociation curve of human blood: implications for avalanche victims", Frontiers in Medicine 8, 808025 (2022),
doi:10.3389/fmed.2021.808025, licence CC BY 4.0. baseline.csv is a sentence of the Results, warm-and-co2.csv is Table 3.

usage:
  python3 -I fetch.py DIR       download the page to DIR, look for each number in it, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

URL = "https://www.frontiersin.org/articles/10.3389/fmed.2021.808025/full"
PAGE = "woyke.html"
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pooled(groups, mean, sd):
    """Mean and standard deviation of all people together, from those of the groups."""
    n = [int(g["people"]) for g in groups]
    m = [float(g[mean]) for g in groups]
    s = [float(g[sd]) for g in groups]
    middle = sum(a * b for a, b in zip(n, m, strict=True)) / sum(n)
    spread = sum((a - 1) * c ** 2 + a * (b - middle) ** 2 for a, b, c in zip(n, m, s, strict=True)) / (sum(n) - 1)
    return middle, math.sqrt(spread)


def check():
    groups, table = rows("baseline.csv"), rows("warm-and-co2.csv")
    p50, hill = pooled(groups, "p50_mean_mmHg", "p50_sd_mmHg"), pooled(groups, "hill_mean", "hill_sd")
    if abs(p50[0] - 27.1) > 0.05:                      # the paper gives this mean below its Table 3
        fault(f"the mean of all half pressures is {p50[0]:.2f}, and the paper says 27.1")
    if abs(p50[1] - 2.64) > 0.01 or abs(hill[0] - 2.545) > 0.001 or abs(hill[1] - 0.149) > 0.001:
        fault(f"other values for all people: {p50[1]:.3f}, {hill[0]:.3f}, {hill[1]:.3f}")
    value = {(float(r["temperature_c"]), float(r["co2_mmHg"])): float(r["p50_mmHg"]) for r in table}
    if len(value) != 9:
        fault("the table has not nine values")
    for (t, co2), p in value.items():                  # warmer and more carbon dioxide: a higher half pressure
        if any((a > t and b >= co2 or a >= t and b > co2) and q <= p for (a, b), q in value.items()):
            fault(f"the value at {t} and {co2} is out of order")
    print(f"30 people: half pressure {p50[0]:.1f} +- {p50[1]:.1f} mmHg, Hill number {hill[0]:.2f} +- {hill[1]:.2f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read())))
    text = text.replace(" )", ")").replace("( ", "(")
    a, b = rows("baseline.csv")
    for what in (f"({a['p50_mean_mmHg']} ± {a['p50_sd_mmHg']} and {b['p50_mean_mmHg']} ± {b['p50_sd_mmHg']} mmHg",
                 f"{a['hill_mean']} ± {a['hill_sd']} and {b['hill_mean']} ± {b['hill_sd']}"):
        if what not in text:
            fault(f"the page does not have: {what}")
    table = rows("warm-and-co2.csv")
    for k in range(0, 9, 3):
        line = " ".join([table[k]["temperature_c"] + "°C", *(r["p50_mmHg"] for r in table[k:k + 3])])
        if line not in text:
            fault(f"the page does not have the row: {line}")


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

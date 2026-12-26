"""Fetch the source of the data set squid-1949 and check the numbers.

A. L. Hodgkin and B. Katz, "The effect of sodium ions on the electrical activity of the giant axon of the squid", The Journal
of Physiology 108, 37-77 (1949), doi:10.1113/jphysiol.1949.sp004310.

usage:
  python3 -I fetch.py DIR       download the two pages of the scan to DIR and check them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images, so the program cannot read them from the scan. The scan is there for a person
who wants to compare. Date of the first download: 2026-12-24.

The checks:
  * the averages of the fifteen fibres are those that the paper prints, 48, 88, 40 and 14 mV;
  * in each row the rest and the overshoot add up to the height of the signal; one row does not, and it is in KNOWN;
  * solutions A to C have one sum of potassium and sodium, and solutions D to G are sea water that was thinned;
  * the equation of Goldman, with the concentrations and ratios of the paper, gives the changes within 5.5 mV, but it
    misses solutions F and G at the top of the signal, as the authors say.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

SCAN = "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5941/1392331/"
PAGES = {"jphysiol01475-0056.png": "e3039b122c8c", "jphysiol01475-0080.png": "376be7ea1f34"}      # pages 43 and 67
HERE = os.path.dirname(os.path.abspath(__file__))
AVERAGE = {"rest_mV": 48, "signal_mV": 88, "overshoot_mV": 40, "after_mV": 14}
KNOWN = {2: "the signal is 93 mV in print, and the rest and the overshoot add up to 91"}
SEA, ARTIFICIAL, INSIDE = (10, 455, 540), (10, 455, 587), (345, 72, 61)                          # K, Na, Cl in mmol/L
RATIOS = {"rest": (1, 0.04, 0.45), "peak": (1, 20, 0.45), "after": (1.8, 0, 0.45)}
MV = 1000 * 8.314462618 * 294.15 / 96485.33212                                                   # RT/F at 21 degrees Celsius
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def goldman(outside, ratio):
    """The voltage outside minus inside in mV, the sign of the paper."""
    (k, na, cl), (pk, pna, pcl) = outside, ratio
    return -MV * math.log((pk * k + pna * na + pcl * INSIDE[2]) / (pk * INSIDE[0] + pna * INSIDE[1] + pcl * cl))


def check():
    rows = table("fifteen-fibres")
    for name, want in AVERAGE.items():
        got = sum(float(r[name]) for r in rows) / len(rows)
        if round(got) != want:
            fault(f"the average of {name} is {got:.1f}, and the paper has {want}")
    for i, r in enumerate(rows, 1):
        if (int(r["rest_mV"]) + int(r["overshoot_mV"]) == int(r["signal_mV"])) == (i in KNOWN):
            fault(f"fibre {i}: rest, overshoot and signal do not add up as expected")
    waters = {r["solution"]: r for r in table("nine-solutions")}
    for s, r in waters.items():
        water = tuple(float(r[k + "_mmol_L"]) for k in ("K", "Na", "Cl"))
        if s in "ABC" and water[0] + water[1] != 465:
            fault(f"solution {s}: potassium and sodium are not 465 mmol/L together")
        if s in "DEFG" and abs(water[1] / 455 - water[2] / 540) > 0.002:
            fault(f"solution {s} is not a thinned sea water")
        for state, ratio in RATIOS.items():
            off = float(r[state + "_change_mV"]) - goldman(water, ratio) + goldman(ARTIFICIAL if s in "ABC" else SEA, ratio)
            if (abs(off) > 5.5) != (state == "peak" and s in "FG"):
                fault(f"solution {s}, {state}: the measured change is {off:.1f} mV away from the equation")
    print(f"{len(rows)} fibres and {len(waters)} solutions; {len(KNOWN)} row of the paper is known not to add up, see KNOWN")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for page, folder in PAGES.items():
        path = os.path.join(out, page)
        if not os.path.exists(path):
            request = urllib.request.Request(SCAN + folder + "/" + page, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        if sha256(path) != want[page]:
            fault(f"{page} is not the image that was read for this data set; compare the tables by eye")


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

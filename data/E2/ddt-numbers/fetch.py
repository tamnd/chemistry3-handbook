#!/usr/bin/env python3
"""DDT and six other substances: how each one shares itself between fat, soil and water, and how long DDT lasts.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the seven profiles into DIR, look for each number in their text, then check

The second needs the program pdftotext (poppler). The extract was typed by hand from the profiles.
Source: the toxicological profiles of the ATSDR, https://www.atsdr.cdc.gov/toxprofiles/, work of the United States government.
Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import math
import os
import re
import subprocess
import sys
import urllib.request

URL = "https://www.atsdr.cdc.gov/toxprofiles/"
HERE = os.path.dirname(os.path.abspath(__file__))
# what must stand in the text of each profile, with one space for each gap
PHRASES = {
    "tp21": ["Log Kow -0.24", "Log Koc 0.73 (estimated)"],
    "tp115": ["Log Kow 1.46", "Log Koc 1.21\u20131.96"],
    "tp3": ["Log Kow 2.13", "Log Koc 1.8\u20131.9"],
    "tp67": ["Log Kow 3.30", "Log Koc 2.05\u20133.97"],
    "tp18": ["Log Kow 3.40", "Log Koc 2.2\u20132.54"],
    "tp90": ["Log octanol/water 5.73", "Log Koc 6.08", "5.22 Kenaga", "3.59"],
    "tp35": [
        "Molecular weight 354.5 318.03b", "Water 0.025 mg/L at 25°Cb 0.12 mg/L", "Log Kow 6.91b 6.51b", "Log Koc 5.18e 4.70f", "8.3x10-6 atm-m3/molb",
        "ranged from 22 days in Sudan to 365 days in China", "the half-life was >672 days", "range from 837 to 6,087 days",
        "from 5% of applied in Tanzania to 15% in Indonesia", "its half-life is estimated to be 37 hours", "about 50% of DDT is adsorbed to particulate matter",
        "estimated half-lives of >150 years", "U.S. soils was about 5.3 years",
    ],
}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    last = -9.0
    for r in rows("fat-and-soil.csv"):
        kow, low, high = float(r["log_kow"]), float(r["log_koc_low"]), float(r["log_koc_high"])
        print(f"{r['substance']:20}Kow {10 ** kow:>12.3g}  Koc {10 ** low:.3g} to {10 ** high:.3g}")
        if kow < last or low > high:
            fault(f"{r['substance']}: order")
        last = kow
    for r in rows("how-long.csv"):
        if r["high_days"] and float(r["low_days"]) > float(r["high_days"]):
            fault(f"{r['where']}: order")
    # the profile gives the rate constant and the concentration of OH beside the 37 hours
    hours = math.log(2) / (3.44e-12 * 1.5e6) / 3600
    if abs(hours - 37) > 0.5:
        fault(f"the half-life with OH is {hours:.1f} hours")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for profile, phrases in PHRASES.items():
        name = profile + ".pdf"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(name + " is not the file that we read")
        text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
        text = re.sub(r"\s+", " ", text)
        for phrase in phrases:
            if phrase not in text:
                fault(f"{name}: not found: {phrase}")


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

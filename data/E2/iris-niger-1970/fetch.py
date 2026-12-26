#!/usr/bin/env python3
"""The heat rays of the earth, seen from a satellite: one spectrum of the instrument IRIS on Nimbus 4, 5 May 1970.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the report into DIR and compare its checksum, then check

The report has the spectrum as a drawing only. The numbers of extract/spectrum.csv were traced from this drawing, as CITATION.md
says, so the program cannot make them again from the file. Source: https://ntrs.nasa.gov/citations/19710026041, a work of the
government of the United States. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://ntrs.nasa.gov/api/citations/19710026041/downloads/19710026041.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
H, C, K = 6.62607015e-34, 299792458.0, 1.380649e-23
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def temperature(n, radiance):
    """The temperature of a black body that sends this radiance (mW per m2, sr and 1/cm) at the wavenumber n (1/cm)."""
    m = 100 * n
    return H * C * m / K / math.log(1 + 2 * H * C * C * m ** 3 / (radiance * 1e-5))


def check():
    with open(os.path.join(HERE, "extract", "spectrum.csv"), newline="", encoding="utf-8") as f:
        rows = [(float(a["wavenumber_per_cm"]), float(a["radiance_mW_per_m2_sr_per_cm"])) for a in csv.DictReader(f)]
    if [n for n, _ in rows] != sorted(n for n, _ in rows):
        fault("the wavenumbers are not in order")
    mean = lambda a, b: sum(temperature(n, r) for n, r in rows if a <= n <= b) / sum(a <= n <= b for n, _ in rows)
    window, ozone = mean(890, 960), mean(1030, 1055)
    bite = (mean(643, 657) + mean(677, 691)) / 2
    peak = max((r, n) for n, r in rows if 650 < n < 685)[1]
    print(f"{len(rows)} points; the window sends as a body of {window:.0f} K, the CO2 band beside its middle as {bite:.0f} K, ozone as {ozone:.0f} K; the peak in the middle is at {peak:.0f}")
    if not (312 < window < 324 and 208 < bite < 222 and 270 < ozone < 300 and 661 < peak < 673):
        fault("a part of the spectrum has another temperature than in the report")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "19710026041.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f, open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as g:
        same = hashlib.sha256(f.read()).hexdigest() in g.read()
    print("the report is the file that we read" if same else "the file of the report has changed since our download")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)

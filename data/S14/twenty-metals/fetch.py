#!/usr/bin/env python3
"""Twenty metals: melting point, density, electrical resistivity and heat conductivity.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the two reports into FOLDER, and check their sums and the numbers

The page of Wikipedia changes from day to day, so it has no sum and is not fetched.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.join(HERE, "..", "..", "S13", "element-cards", "extract", "cards.csv")
URLS = {"report.pdf": "https://pubs.usgs.gov/bul/2131/report.pdf", "jpcrd7.pdf": "https://srd.nist.gov/JPCRD/jpcrd7.pdf"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def metals():
    """Symbol, melting point in degrees Celsius, density, and current and heat compared with copper = 100."""
    rows = read(os.path.join(HERE, "extract", "metals.csv"))
    copper = next(r for r in rows if r["symbol"] == "Cu")
    r0, h0 = float(copper["resistivity_1e-8_ohm_m"]), float(copper["heat_W_per_m_K"])
    return [(r["symbol"], float(r["melting_K"]) - 273.15, float(r["density_g_per_cm3"]),
             100 * r0 / float(r["resistivity_1e-8_ohm_m"]), 100 * float(r["heat_W_per_m_K"]) / h0) for r in rows]


def check():
    rows = read(os.path.join(HERE, "extract", "metals.csv"))
    if rows != read(os.path.join(HERE, "typed-again", "metals.csv")):
        fault("the two readings differ")
    if len({r["symbol"] for r in rows}) != 20:
        fault("there are not twenty metals")
    cards = {r["symbol"]: r for r in read(CARDS)}
    for r in rows:
        c = cards.get(r["symbol"])
        if c and any(float(r[k]) != float(c[k]) for k in ("melting_K", "density_g_per_cm3")):
            fault(f"{r['symbol']}: not the values of the element card")
        lorenz = float(r["heat_W_per_m_K"]) * float(r["resistivity_1e-8_ohm_m"]) * 1e-8 / float(r["resistivity_K"])
        if not 2.0e-8 < lorenz < (4.1e-8 if r["symbol"] == "Cr" else 3.2e-8):      # W ohm / K2; near 2.4e-8, chromium is far off
            fault(f"{r['symbol']}: heat and current do not fit together, {lorenz:.2e}")
    for s, melts, density, current, heat in sorted(metals(), key=lambda m: -m[3]):
        print(f"{s:3} melts at {melts:5.0f} degrees Celsius  {density:6.3f} g/cm3  current {current:5.1f}  heat {heat:5.1f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for name, url in URLS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
                f.write(page.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(name + " is not the file that we read")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)

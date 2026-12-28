"""Fetch the record of the data set earth-from-space and check the numbers.

The heat light of the Earth in thirteen strips of the spectrum above three places, from the Zenodo record 17477038 of
Chen, Huang, Yue and others, https://zenodo.org/records/17477038.

usage:
  python3 -I fetch.py DIR       download the two files to DIR, compare their checksums, and read them when h5py is there
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-26.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://zenodo.org/records/17477038/files/{}?download=1"
FILES = ("OLR_AIRS_SAT1_clearsky.nc", "OLR_AIRS_SAT2_clearsky.nc")
H, C, K = 6.62607015e-34, 2.99792458e8, 1.380649e-23
# the temperature that each strip shows, in kelvin, as the book prints it
SEEN = {
    "land": (270.5, 280.7, 264.3, 282.5, 283.0, 282.6, 274.8, 239.8, 226.8, 225.6, 245.1, 265.8, 275.1),
    "cold": (241.9, 245.5, 234.3, 246.5, 246.8, 247.2, 244.7, 226.1, 209.3, 212.5, 231.0, 243.2, 247.3),
    "plateau": (208.8, 209.1, 208.6, 208.5, 208.1, 208.2, 210.2, 205.9, 208.9, 207.4, 210.5, 209.2, 209.5),
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def light(kelvin, first, last, steps=60):
    """The heat light of a black body between two wavelengths in um, in W/m2, in all directions upward."""
    low, high = 1e6 / last, 1e6 / first
    width = (high - low) / steps
    total = 0.0
    for i in range(steps + 1):
        wave = low + i * width
        weight = 1 if i in (0, steps) else 4 if i % 2 else 2
        total += weight * wave**3 / math.expm1(H * C * wave / (K * kelvin))
    return math.pi * 2 * H * C * C * total * width / 3


def temperature(watts, first, last):
    low, high = 100.0, 400.0
    for _ in range(50):
        middle = (low + high) / 2
        if light(middle, first, last) < watts:
            low = middle
        else:
            high = middle
    return low


def check():
    rows = table("strips.csv")
    if sorted(r["place"] for r in table("places.csv")) != sorted(SEEN):
        fault("the places are not the three places")
    for place, seen in SEEN.items():
        here = [r for r in rows if r["place"] == place]
        if len(here) != len(seen):
            fault(f"{place} has {len(here)} strips and not {len(seen)}")
        for before, after in zip(here, here[1:]):
            if before["to_um"] != after["from_um"]:
                fault(f"{place}: a gap after the strip {before['channel']}")
        for row, kelvin in zip(here, seen):
            found = temperature(float(row["heat_w_m2"]), float(row["from_um"]), float(row["to_um"]))
            if abs(found - kelvin) > 0.06:
                fault(f"{place}, strip {row['channel']}: {found:.2f} K and not {kelvin}")
    print(f"{len(rows)} strips at {len(SEEN)} places, and the temperatures of the book follow from them")


def compare(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: digest for digest, name in (line.split() for line in f)}
    for name in FILES:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(name), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as reply, open(path, "wb") as f:
                f.write(reply.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != sums[name]:
                fault(f"{name} has another checksum")
    try:
        import h5py
    except ImportError:
        print("no h5py: the checksums are compared, the numbers inside the files are not")
        return
    rows = table("strips.csv")
    for place in table("places.csv"):
        with h5py.File(os.path.join(out, place["file"])) as f:
            column = f["OLR_spectral_AIRS"][:, int(place["column"])]
        for row in rows:
            if row["place"] == place["place"] and abs(column[int(row["channel"]) - 1] - float(row["heat_w_m2"])) > 6e-4:
                fault(f"{place['place']}, strip {row['channel']}: the file has another number")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Three dyes of the leaf from the open pages of the Oregon Medical Laser Center.

usage:
  python3 -I fetch.py DIR       get the three files (65 kB) into DIR, make the table again, and compare it
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import hashlib
import io
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://omlc.org/spectra/PhotochemCAD/data/"
DYES = (("beta_carotene", "041-abs.txt"), ("chlorophyll_a", "123-abs.txt"), ("chlorophyll_b", "125-abs.txt"))
PLACES = range(380, 701, 2)

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def points(text):
    """The pairs of a file: wavelength in nm and coefficient in L/(mol cm)."""
    rows = [line.split() for line in text.splitlines() if line.strip() and not line.startswith("#")]
    return [(float(a), float(b)) for a, b in rows]


def at(pairs, x):
    """The value at x on the straight line between the two neighbours in the file."""
    for (a, p), (b, q) in zip(pairs, pairs[1:], strict=False):
        if a <= x <= b:
            return p + (q - p) * (x - a) / (b - a)
    raise ValueError(f"{x} nm is not in the file")


def table(files):
    text = io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    out.writerow(["wavelength_nm", *(name for name, _ in DYES)])
    for x in PLACES:
        out.writerow([x, *(round(at(files[name], x)) for name, _ in DYES)])
    return text.getvalue()


def sums():
    """The names with "/" are files of this folder; the others are the files of the page."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    for name, want in sums().items():
        if "/" in name:
            with open(os.path.join(HERE, name), "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != want:
                    fault(f"{name}: the checksum differs")
    with open(os.path.join(HERE, "extract", "coefficients.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [int(r["wavelength_nm"]) for r in rows] != list(PLACES):
        fault("the wavelengths are not 380 to 700 nm in steps of 2 nm")
    print(f"coefficients: {len(rows)} rows")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    files = {}
    for name, source in DYES:
        path = os.path.join(out, source)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + source, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(2)
        with open(path, "rb") as f:
            raw = f.read()
        if hashlib.sha256(raw).hexdigest() != sums().get(source):
            fault(f"{source}: the checksum differs")
        files[name] = points(raw.decode("utf-8"))
    return table(files)


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] == "--check":
        check()
    else:
        with open(os.path.join(HERE, "extract", "coefficients.csv"), encoding="utf-8") as f:
            if f.read() != fetch(args[0]):
                fault("extract/coefficients.csv is another table than the one made now")
    print("ok" if not faults else f"{len(faults)} faults")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""13 infrared spectra of the Chemotion Repository: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the files to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the copies in extract/ only, without the network
"""

import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.chemotion-repository.net/api/v1/public/download/attachment?id="

# file, bands of the book per centimetre
BANDS = {
    "ketone-on-ring-712450.dx": [1676],
    "amino-nitrile-719006.dx": [3381, 3336, 2232],
    "phenol-diester-375606.dx": [1762],
    "phenol-diester-2-375947.dx": [1761],
    "amino-ester-468524.dx": [3471, 3366, 1703],
    "amino-ester-2-560010.dx": [3469, 3367, 1704],
    "diacid-316107.dx": [1701, 1677],
    "dimethyl-ester-313335.dx": [2953, 1727],
    "enal-497861.dx": [1669, 1628],
    "keto-ester-575862.dx": [1720, 1664],
    "amide-acid-139847.dx": [1710, 1634],
    "alkyne-one-end-584324.dx": [2208],
    "alkyne-same-ends-584539.dx": [],
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def spectrum(path):
    """The wavenumbers and the transmittance of a JCAMP-DX file with equal steps."""
    head, values, on = {}, [], False
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("##"):
                key, _, value = line[2:].strip().partition("=")
                head[key], on = value, key == "XYDATA"
            elif on:
                values += [int(t) for t in re.findall(r"[+-]\d+", line)]
    n, first, last = int(head["NPOINTS"]), float(head["FIRSTX"]), float(head["LASTX"])
    if len(values) != n or abs(values[0] * float(head["YFACTOR"]) - float(head["FIRSTY"])) > 1e-6:
        fault(f"{os.path.basename(path)}: the list of points is not complete")
    return [first + (last - first) * i / (n - 1) for i in range(n)], [v * float(head["YFACTOR"]) for v in values]


def check():
    folder, count = os.path.join(HERE, "extract"), 0
    if sorted(os.listdir(folder)) != sorted(BANDS):
        fault("the files are not those of the list")
    for name, bands in BANDS.items():
        x, y = spectrum(os.path.join(folder, name))
        for band in bands:
            count += 1
            if not any(abs(x[i] - band) < 5 and y[i] == min(y[i - 3:i + 4]) for i in range(3, len(y) - 3)):
                fault(f"{name}: no valley at {band}")
    print(f"{len(BANDS)} spectra, {count} bands")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, value in wanted().items():
        if name.startswith("extract/"):
            continue
        path = os.path.join(out, name)
        if not os.path.exists(path):
            number = re.search(r"-(\d+)[.]dx$", name)[1]
            request = urllib.request.Request(URL + number, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != value:
                fault(f"{path} is not the file of 2026-12-23")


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

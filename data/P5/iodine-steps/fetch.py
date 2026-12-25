#!/usr/bin/env python3
"""Bands of iodine vapour from the open atlas of Mainz.

usage:
  python3 -I fetch.py DIR       get the archive (126 MB) into DIR, make the two tables again, and compare them
  python3 -I fetch.py --check   check the two tables only, without the network
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ARCHIVE = "uv-vis-spectral-atlas-2013-06-24.zip"
URL = f"https://zenodo.org/records/6951/files/{ARCHIVE}?download=1"
ARCHIVE_MD5 = "617a822cef2117f4390cce8b407180bf"
SOURCE = "I2_Saiz-Lopez(2004)_295K_182-750nm.txt"
MEMBER = "cross_sections/Halogens+mixed halogens/" + SOURCE
LOW, HIGH = 400.0, 700.0
# Constants of the two states (WebBook of NIST, huberherzberg2026), in 1/cm. They number the bands.
FLOOR = 15769.01
UPPER = (125.697, -0.7642, -0.00178, -0.0000738, 0.00000103)
LOWER = (214.502, -0.6147)
COLD = range(18, 51)
HOT = range(18, 29)

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def height(constants, v):
    return sum(k * (v + 0.5) ** (i + 1) for i, k in enumerate(constants))


def origin(upper, lower):
    return FLOOR + height(UPPER, upper) - height(LOWER, lower)


def spectrum(text):
    rows = []
    for line in text.splitlines():
        part = line.split()
        if len(part) == 2 and LOW <= float(part[0]) <= HIGH:
            rows.append((part[0], part[1]))
    return rows


def bands(rows):
    """Each band: the maximum that stands nearest to its computed origin, and not more than 13 1/cm below it."""
    points = [(float(a), float(b)) for a, b in rows]
    tops = []
    for i in range(2, len(points) - 2):
        near = [p[1] for p in points[i - 2 : i + 3]]
        if near[2] == max(near) and near[2] > near[0] and near[2] > near[4]:
            tops.append(i)
    out = []
    for lower, uppers in ((0, COLD), (1, HOT)):
        for upper in uppers:
            place = origin(upper, lower)
            found = [i for i in tops if -13 < 1e7 / points[i][0] - place < 5]
            if not found:
                fault(f"no maximum for the band {upper} from {lower}")
                continue
            best = min(found, key=lambda i: abs(1e7 / points[i][0] - place + 4))
            out.append((str(upper), str(lower), rows[best][0], rows[best][1], f"{place:.1f}"))
    return out


def write(name, head, rows):
    text = io.StringIO()
    csv.writer(text, lineterminator="\n").writerows([head, *rows])
    return name, text.getvalue()


def tables(rows):
    return (
        write("spectrum", ("wavelength_nm", "cross_section_cm2"), rows),
        write("bands", ("v_upper", "v_lower", "wavelength_nm", "cross_section_cm2", "origin_computed_per_cm"), bands(rows)),
    )


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return f.read()


def compare(rows):
    for name, text in tables(rows):
        if read(name) != text:
            fault(f"extract/{name}.csv is another table than the one made now")
        print(f"{name}: {len(text.splitlines()) - 1} rows")


def sums():
    """The names with "/" are files of this folder; the other one is the file in the archive."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    for name, want in sums().items():
        if "/" in name:
            with open(os.path.join(HERE, name), "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != want:
                    fault(f"{name}: the checksum differs")
    rows = [tuple(r) for r in csv.reader(io.StringIO(read("spectrum")))][1:]
    compare(rows)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, ARCHIVE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=900) as got, open(path, "wb") as f:
            while block := got.read(1 << 20):
                f.write(block)
    with open(path, "rb") as f:
        if hashlib.file_digest(f, "md5").hexdigest() != ARCHIVE_MD5:
            fault("the archive is not the file that the record at Zenodo names")
    with zipfile.ZipFile(path) as z:
        raw = z.read(MEMBER)
    if hashlib.sha256(raw).hexdigest() != sums()[SOURCE]:
        fault(f"{SOURCE}: the checksum differs")
    return spectrum(raw.decode("ascii"))


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] == "--check":
        check()
    else:
        compare(fetch(args[0]))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

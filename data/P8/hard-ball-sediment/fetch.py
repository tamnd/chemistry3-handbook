#!/usr/bin/env python3
"""Hard balls that lie in a tall box under their own weight: get the source and check the numbers.

usage:
  python fetch.py           get the archive of the source into a new folder, check its sum and compare it with extract/
  python fetch.py --check   check extract/ without the network

The archive comes from one version of a Zenodo record, so it cannot change. Its sum stands in SHA256SUMS.
"""

import csv
import hashlib
import io
import math
import os
import sys
import tarfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "data_hs_in_gravity.tar.gz"
URL = "https://zenodo.org/records/23502013/files/" + NAME
METHODS = ("MC", "MD")  # set 0 of each file is Monte Carlo, set 1 is molecular dynamics


def table():
    with open(
        os.path.join(HERE, "extract", "profiles.csv"), newline="", encoding="utf-8"
    ) as f:
        return [
            (r["gravity"], r["method"], r["height"], r["number_density"])
            for r in csv.DictReader(f)
        ]


def sets(text):
    """The number columns of the sets of a Grace file."""
    out = []
    for part in text.split("@type xy\n")[1:]:
        out.append(
            [line.split()[:2] for line in part.split("\n&")[0].split("\n") if line]
        )
    return out


def source(data):
    """The rows of extract/profiles.csv from the bytes of the archive."""
    rows = []
    with tarfile.open(fileobj=io.BytesIO(data)) as box:
        members = {m.name.split("/")[-1]: m for m in box.getmembers() if m.isfile()}
        for g in ("0.5", "1.0", "2.0"):
            text = (
                box.extractfile(members[f"rho_g_{g}.agr"])
                .read()
                .decode("utf-8", "replace")
            )
            found = sets(text)
            if len(found) != 2:
                raise ValueError(f"{len(found)} sets in place of 2")
            for method, points in zip(METHODS, found, strict=True):
                rows += [(g, method, z, r) for z, r in points]
    return rows


def fetch():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {
            line.split("  ", 1)[1].strip(): line.split("  ", 1)[0]
            for line in f
            if line.strip()
        }
    with urllib.request.urlopen(URL, timeout=100) as answer:
        data = answer.read()
    if hashlib.sha256(data).hexdigest() != sums[NAME]:
        print("fault: another sum than in SHA256SUMS:", NAME)
        return 1
    same = source(data) == table()
    print(
        "same numbers as in extract"
        if same
        else "fault: other numbers than in extract"
    )
    return 0 if same else 1


def check():
    faults = 0
    for g in ("0.5", "1.0", "2.0"):
        for method in METHODS:
            points = [
                (float(z), float(r)) for a, b, z, r in table() if (a, b) == (g, method)
            ]
            if not points or points != sorted(points) or min(r for _, r in points) < 0:
                faults += 1
                print("fault: no points, a wrong order or a negative density", g, method)
                continue
            start = max(z for z, r in points if r > 0.05)
            top = [(z, math.log(r)) for z, r in points if z > start and r > 0.002]
            mz = sum(z for z, _ in top) / len(top)
            ml = sum(v for _, v in top) / len(top)
            slope = sum((z - mz) * (v - ml) for z, v in top) / sum(
                (z - mz) ** 2 for z, _ in top
            )
            print(
                f"gravity {g} {method}: {len(points)} points, length of the thin top {-1 / slope:.2f}, "
                f"simple law {1 / float(g):.2f}, balls over one square {sum(r for _, r in points) * 0.1:.2f}"
            )
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)

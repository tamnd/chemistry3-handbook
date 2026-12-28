#!/usr/bin/env python3
"""Nineteen nitrogen isotherms of the program BETSI: get the source and check the numbers.

usage:
  python fetch.py           get the files of the source into a new folder, check their sums and compare them with extract/
  python fetch.py --check   check extract/ without the network

The files come from one commit of the repository, so they cannot change. The sums of the sources stand in SHA256SUMS.
"""

import csv
import hashlib
import os
import sys
import tempfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://raw.githubusercontent.com/nakulrampal/betsi-gui/e68e3def588ef46116ce32677cdf51401f261701/betsi/data/"
FILES = {
    "Al fumarate.csv": ("Al%20fumarate.csv", "isotherms.csv"),
    "DMOF-1.csv": ("DMOF-1.csv", "isotherms.csv"),
    "EXP_ZIF-8powder.csv": ("EXP_ZIF-8powder.csv", "isotherms.csv"),
    "HKUST-1.csv": ("HKUST-1.csv", "isotherms.csv"),
    "MCM-41.csv": ("MCM-41.csv", "isotherms.csv"),
    "MIL-100.csv": ("MIL-100.csv", "isotherms.csv"),
    "MIL-101.csv": ("MIL-101.csv", "isotherms.csv"),
    "MOF-5.csv": ("MOF-5.csv", "isotherms.csv"),
    "Mg-MOF-74.csv": ("Mg-MOF-74.csv", "isotherms.csv"),
    "NU-1000.csv": ("NU-1000.csv", "isotherms.csv"),
    "NU-1102.csv": ("NU-1102.csv", "isotherms.csv"),
    "NU-1104.csv": ("NU-1104.csv", "isotherms.csv"),
    "NU-1105.csv": ("NU-1105.csv", "isotherms.csv"),
    "PCN-777.csv": ("PCN-777.csv", "isotherms.csv"),
    "TPB-DMTP-COF.csv": ("TPB-DMTP-COF.csv", "isotherms.csv"),
    "UiO-66-NH2.csv": ("UiO-66-NH2.csv", "isotherms.csv"),
    "UiO-66.csv": ("UiO-66.csv", "isotherms.csv"),
    "ZIF-8.csv": ("ZIF-8.csv", "isotherms.csv"),
    "Zeolite-13X.csv": ("Zeolite-13X.csv", "isotherms.csv"),
}


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def source(path):
    """The points of a file of BETSI as (relative pressure, uptake)."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))[1:]
    return [(float(r[0]), float(r[1])) for r in rows if len(r) > 1 and r[0].strip()]


def here(target, name):
    """The same points from extract/."""
    return [
        (float(r["relative_pressure"]), float(r["uptake_cm3_stp_per_g"]))
        for r in table(target)
        if r["solid"] == name[:-4]
    ]


def fetch():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {
            line.split("  ", 1)[1].strip(): line.split("  ", 1)[0]
            for line in f
            if line.strip()
        }
    faults = 0
    with tempfile.TemporaryDirectory() as folder:
        for name, (path, target) in FILES.items():
            with urllib.request.urlopen(BASE + path, timeout=60) as answer:
                data = answer.read()
            if hashlib.sha256(data).hexdigest() != sums[name]:
                faults += 1
                print("fault: another sum than in SHA256SUMS:", name)
                continue
            copy = os.path.join(folder, name)
            with open(copy, "wb") as f:
                f.write(data)
            same = source(copy) == here(target, name)
            faults += not same
            print(
                "same numbers as in extract:"
                if same
                else "fault: other numbers than in extract:",
                name,
            )
    return faults


def check():
    faults = 0
    points = table("isotherms.csv")
    solids = {r["solid"] for r in points}
    if len(points) != 1422 or len(solids) != 19:
        faults += 1
        print(f"fault: {len(points)} points of {len(solids)} solids, want 1422 of 19")
    for r in points:
        if not (
            0 < float(r["relative_pressure"]) < 1.01
            and float(r["uptake_cm3_stp_per_g"]) > 0
        ):
            faults += 1
            print("fault: a pressure or an uptake that cannot be:", r)
    areas = table("areas.csv")
    if {r["solid"] for r in areas} != solids - {"EXP_ZIF-8powder"}:
        faults += 1
        print("fault: areas.csv must have the 18 solids of the isotherms")
    print(
        f"{len(points)} points of {len(solids)} solids; NU-1104: 61 laboratories differ by {next(r['range_of_61_m2_per_g'] for r in areas if r['solid'] == 'NU-1104')} m2/g"
    )
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)

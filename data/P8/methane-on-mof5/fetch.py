#!/usr/bin/env python3
"""Methane and ethane on the framework MOF-5 at 298 K: get the source and check the numbers.

usage:
  python fetch.py           get the files of the source into a new folder, check their sums and compare them with extract/
  python fetch.py --check   check extract/ without the network

The files come from one commit of the repository, so they cannot change. The sums of the sources stand in SHA256SUMS.
"""

import csv
import hashlib
import json
import os
import sys
import tempfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://raw.githubusercontent.com/pauliacomi/pyGAPS/34279c1bd373adfbde054ca75e33b695d1151a2b/"
FILES = {
    "methane.json": (
        "docs/examples/data/iast/MOF-5(Zn)%20CH4%20298K.json",
        "gases.csv",
    ),
    "ethane.json": (
        "docs/examples/data/iast/MOF-5(Zn)%20C2H6%20298K.json",
        "gases.csv",
    ),
}


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def source(path):
    """The points of a file of pyGAPS as (pressure, uptake, branch)."""
    with open(path, encoding="utf-8") as f:
        points = json.load(f)["isotherm_data"]
    return [(p["pressure"], p["loading"], p.get("branch", "ads")) for p in points]


def here(target, name):
    """The same points from extract/."""
    return [
        (float(r["pressure_bar"]), float(r["uptake_mmol_per_g"]), r["branch"])
        for r in table(target)
        if r["gas"] == name[:-5]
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
    points = table("gases.csv")
    for gas, many, top in (("methane", 26, 150), ("ethane", 19, 50)):
        a = [
            (float(r["pressure_bar"]), float(r["uptake_mmol_per_g"]))
            for r in points
            if r["gas"] == gas
        ]
        if len(a) != many or a[-1][0] != top or sorted(a) != a:
            faults += 1
            print("fault: another number of points, another end or a wrong order:", gas)
        known = dict(a)
        print(
            f"{gas}: {known[1]:.3f} mmol/g at 1 bar, {known[10]:.2f} at 10 bar, {a[-1][1]:.2f} at {top} bar"
        )
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)

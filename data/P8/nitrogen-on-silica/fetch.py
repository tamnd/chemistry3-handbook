#!/usr/bin/env python3
"""Nitrogen on a silica at 77 K: get the source and check the numbers.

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
    "sio2.json": (
        "docs/examples/data/characterisation/SiO2%20N2%2077K.json",
        "nitrogen.csv",
    ),
    "lichrospher.csv": (
        "src/pygaps/data/stdiso/LiChrospher%20Si-1000%20silica.csv",
        "lichrospher.csv",
    ),
}


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def source(path):
    """The points of a file of pyGAPS as (pressure, uptake, branch)."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if path.endswith(".csv"):
        rows = (
            line.split(",")
            for line in text.split("pressure,loading,branch\n")[1].split("\n")
            if line
        )
        return [(float(p), float(n), b) for p, n, b in rows]
    return [
        (p["pressure"], p["loading"], p.get("branch", "ads"))
        for p in json.loads(text)["isotherm_data"]
    ]


def here(target, name):
    """The same points from extract/."""
    column = "relative_pressure" if name.endswith(".csv") else "pressure_bar"
    return [
        (float(r[column]), float(r["uptake_mmol_per_g"]), r["branch"])
        for r in table(target)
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
    points = table("nitrogen.csv")
    up = [
        (float(r["relative_pressure"]), float(r["uptake_mmol_per_g"]))
        for r in points
        if r["branch"] == "ads"
    ]
    if len(points) != 42 or up != sorted(up):
        faults += 1
        print("fault: another number of points or a wrong order")
    a = [(x, x / (n * (1 - x))) for x, n in up if 0.05 <= x <= 0.30]
    mx, my = sum(x for x, _ in a) / len(a), sum(y for _, y in a) / len(a)
    slope = sum((x - mx) * (y - my) for x, y in a) / sum((x - mx) ** 2 for x, _ in a)
    cut = my - slope * mx
    layer = 1 / (slope + cut)
    print(
        f"{len(up)} points up, {len(points) - len(up)} down; window 0.05 to 0.30: {len(a)} points, layer {layer:.3f} mmol/g, C {1 + slope / cut:.1f}, area {layer * 6.02214076 * 16.2:.1f} m2/g"
    )
    if len(table("lichrospher.csv")) != 102:
        faults += 1
        print("fault: another number of points in lichrospher.csv")
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)

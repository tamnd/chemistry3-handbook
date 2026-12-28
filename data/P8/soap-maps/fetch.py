#!/usr/bin/env python3
"""Three maps of soap and water: get the source and check the numbers.

usage:
  python fetch.py           get the file of the source (113 MB), check its sum and compare it with extract/
  python fetch.py --check   check extract/ without the network

The file comes from one version of a figshare record. Its sum stands in SHA256SUMS.
"""

import csv
import hashlib
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "PhDat.json"
RECORD = "https://api.figshare.com/v2/articles/29071202"
SOAPS = {"SDS": "99", "CTAB": "138", "DDAB": "140"}  # our short name and the number in the source
STEP = 2  # degrees between two lines of the table
AXES = ("temperature_(degC)", "composition_(wt%)")
COLUMNS = ("soap", "temperature_C", "from_wt_percent", "to_wt_percent", "state")


def table():
    with open(os.path.join(HERE, "extract", "maps.csv"), newline="", encoding="utf-8") as f:
        return [tuple(r[k] for k in COLUMNS) for r in csv.DictReader(f)]


def source(data):
    """The rows of extract/maps.csv from the bytes of the source."""
    records = json.loads(data)
    rows = []
    for soap, number in SOAPS.items():
        text = records[number]["Data"]
        columns = {k: json.loads(v.replace("nan", "NaN")) for k, v in text.items()}
        states = [k for k in columns if k not in AXES]
        points = {}
        for i, (t, w) in enumerate(zip(columns[AXES[0]], columns[AXES[1]], strict=True)):
            if t >= 0 and t % STEP == 0:
                points[int(t), int(w)] = max(states, key=lambda s: columns[s][i])
        for t in sorted({t for t, _ in points}):
            start = 0
            for w in range(1, 102):
                if points.get((t, w)) != points[t, start]:
                    rows.append((soap, str(t), str(start), str(w - 1), points[t, start]))
                    start = w
    return rows


def fetch():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {line.split("  ", 1)[1].strip(): line.split("  ", 1)[0] for line in f if line.strip()}
    with urllib.request.urlopen(RECORD, timeout=60) as answer:
        files = {f["name"]: f["download_url"] for f in json.load(answer)["files"]}
    with urllib.request.urlopen(files[NAME], timeout=600) as answer:
        data = answer.read()
    if hashlib.sha256(data).hexdigest() != sums[NAME]:
        print("fault: another sum than in SHA256SUMS:", NAME)
        return 1
    same = source(data) == table()
    print("same numbers as in extract" if same else "fault: other numbers than in extract")
    return 0 if same else 1


def check():
    faults = 0
    lines = {}
    for soap, t, a, b, state in table():
        lines.setdefault((soap, int(t)), []).append((int(a), int(b), state))
    for key, parts in lines.items():
        ends = [-1] + [b for _, b, _ in parts]
        if [a for a, _, _ in parts] != [b + 1 for b in ends[:-1]] or ends[-1] != 100:
            faults += 1
            print("fault: a gap or an overlap in the line", key)
    for soap in SOAPS:
        ts = sorted(t for s, t in lines if s == soap)
        if ts != list(range(ts[0], 101, STEP)):
            faults += 1
            print("fault: a temperature is missing for", soap)
        line = ", ".join(f"{a}-{b} {s}" for a, b, s in lines[soap, 70])
        print(f"{soap}: {len(ts)} lines from {ts[0]} to {ts[-1]} degrees; at 70 degrees: {line}")
    return faults


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if (check() if sys.argv[1:] else check() + fetch()) else 0)

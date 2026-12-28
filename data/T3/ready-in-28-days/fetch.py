#!/usr/bin/env python3
"""Ready or not ready in 28 days: a few counts in the formula for 1055 substances, and whether a test in a flask found them

broken down in 28 days.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the set into DIR, rebuild the extract, compare it with the one in the repository, then check

The set is "QSAR biodegradation" of the UCI Machine Learning Repository (Mansouri and others, 2013). The file `biodeg.csv` has 41
numbers for each substance and the class RB (ready) or NRB (not ready). The extract keeps seven of the numbers and the class, and
nothing that would name the substance. Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ZIP = "https://archive.ics.uci.edu/static/public/254/qsar+biodegradation.zip"
# the columns of biodeg.csv that the extract keeps, 0-indexed, with the name of the extract
KEEP = [("nX", 40), ("NssssC", 5), ("nArNO2", 19), ("nArCOOR", 39), ("nCIR", 22), ("nO", 9), ("nN", 37)]
TRAIN = 837                                                          # the first rows are the training set, the rest the test set
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rule(d):
    """The rule of Chapter 9: no halogen, no carbon with four carbon neighbours, no nitro group on a ring, at least one oxygen, at
    most one ring. It says yes to a substance that it expects to break down."""
    return d["nX"] == 0 and d["NssssC"] == 0 and d["nArNO2"] == 0 and d["nO"] >= 1 and d["nCIR"] <= 1


def check():
    data = rows("signs.csv")
    for r in data:
        for k in [k for k, _ in KEEP] + ["row"]:
            r[k] = int(r[k])
        r["ready"] = r["class"] == "RB"
    if len(data) != 1055:
        fault(f"there are {len(data)} rows, not 1055")
    ready = sum(r["ready"] for r in data)
    print(f"ready: {ready} of {len(data)} ({100 * ready / len(data):.1f} percent)")
    if ready != 356:
        fault(f"{ready} are ready, not 356")
    train = [r for r in data if r["part"] == "train"]
    test = [r for r in data if r["part"] == "test"]
    if (len(train), sum(r["ready"] for r in train)) != (TRAIN, 284):
        fault("the training set is not 837 with 284 ready")
    if (len(test), sum(r["ready"] for r in test)) != (1055 - TRAIN, 72):
        fault("the test set is not 218 with 72 ready")
    # the five signs of Table F: how many have the sign, the share ready with it and without it
    signs = {"a halogen atom": (lambda r: r["nX"] > 0, 232, 6.0, 41.6),
             "a carbon with four carbon neighbours": (lambda r: r["NssssC"] > 0, 149, 6.7, 38.2),
             "a nitro group on a ring": (lambda r: r["nArNO2"] > 0, 63, 3.2, 35.7),
             "an ester on a benzene ring": (lambda r: r["nArCOOR"] > 0, 30, 73.3, 32.6),
             "no ring at all": (lambda r: r["nCIR"] == 0, 357, 54.1, 23.4)}
    for name, (has, n, with_, without) in signs.items():
        got = [r for r in data if has(r)]
        rest = [r for r in data if not has(r)]
        pw = 100 * sum(r["ready"] for r in got) / len(got)
        po = 100 * sum(r["ready"] for r in rest) / len(rest)
        print(f"{name}: {len(got)} have it, {pw:.1f} percent ready, {po:.1f} percent without")
        if (len(got), round(pw, 1), round(po, 1)) != (n, with_, without):
            fault(f"{name}: the book has {n}, {with_}, {without}")
    # the rule, on all 1055
    yes = [r for r in data if rule(r)]
    right = sum(r["ready"] for r in yes)
    clears = sum(not r["ready"] for r in data if not rule(r))
    finds = 100 * right / ready
    print(f"rule: yes to {len(yes)}, right for {right}; finds {finds:.1f} percent, clears {100 * clears / (len(data) - ready):.1f} percent")
    if (len(yes), right) != (387, 263):
        fault(f"the rule says yes to {len(yes)} and is right {right} times, not 387 and 263")
    if (round(finds), round(100 * clears / (len(data) - ready))) != (74, 82):
        fault("the rule does not find 74 percent and clear 82 percent")


def build(out):
    """Read biodeg.csv in `out` and write the extract there, so that it can be compared with the one in the repository."""
    with open(os.path.join(out, "biodeg.csv"), newline="", encoding="utf-8") as f:
        src = list(csv.reader(f, delimiter=";"))
    lines = io.StringIO()
    w = csv.writer(lines, lineterminator="\n")
    w.writerow(["row", "part"] + [k for k, _ in KEEP] + ["class"])
    for i, r in enumerate(src):
        part = "train" if i < TRAIN else "test"
        w.writerow([i + 1, part] + [int(float(r[col])) for _, col in KEEP] + [r[41]])
    return lines.getvalue()


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        return f.read()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    blob = get(ZIP, os.path.join(out, "qsar_biodegradation.zip"))
    if hashlib.sha256(blob).hexdigest() != want.get("qsar_biodegradation.zip"):
        fault("the downloaded zip is not the file that we read")
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        z.extract("biodeg.csv", out)
    with open(os.path.join(out, "biodeg.csv"), "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want.get("biodeg.csv"):
            fault("biodeg.csv in the zip is not the file that we read")
    built = build(out)
    with open(os.path.join(HERE, "extract", "signs.csv"), encoding="utf-8") as f:
        if built != f.read():
            fault("the extract rebuilt from the set differs from extract/signs.csv")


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

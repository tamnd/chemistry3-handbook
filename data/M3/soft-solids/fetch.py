#!/usr/bin/env python3
"""Rubber and polyethylene that were pulled: the numbers of section 4.3.

usage:
  python3 -I fetch.py            print the numbers of the chapter from extract/
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FOLDER     get the two files of the sources, put them there, and write extract/ again
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {
    "CODEs.zip": "https://zenodo.org/records/21915635/files/CODEs.zip?download=1",
    "s002.xlsx": "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0339854.s002",
}
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def rubber(data):
    """The stretch and the stress of the pull in one direction, from the file of numbers of the archive."""
    text = zipfile.ZipFile(io.BytesIO(data)).read("CODEs/RUBBER/rubber20_data.py").decode()
    part = text[text.index('"UT"'):text.index('"ET"')]
    a, b = ([float(v) for v in re.findall(r"\d+\.\d+", p)] for p in re.findall(r"\[(.*?)\]", part, re.S))
    assert len(a) == len(b) == 14
    return list(zip(a, b))


def polyethylene(data):
    """The five pulls of the sheet as (number of the pull, strain in percent, stress in MPa)."""
    z = zipfile.ZipFile(io.BytesIO(data))
    words = ["".join(t.text or "" for t in si.iter(NS + "t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    out = []
    for r in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(NS + "row"):
        row = {}
        for c in r.iter(NS + "c"):
            v = c.find(NS + "v")
            text = "" if v is None else words[int(v.text)] if c.get("t") == "s" else v.text
            if re.fullmatch(r"[0-9.]+", text):
                row[re.match("[A-Z]+", c.get("r")).group()] = float(text)
        out += [(n, row[x], row[y]) for n, (x, y) in enumerate(("BC", "DE", "FG", "HI", "JK"), 1) if x in row and y in row]
    return sorted(out)


def write(folder):
    got = {}
    for name, url in FILES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got[name] = f.read()
        print(name, hashlib.sha256(got[name]).hexdigest())
    a = ["# Stretch is the length over the length at the start, stress is the pull over the area at the start, in MPa.", "stretch,stress_mpa"]
    a += [f"{x},{y}" for x, y in rubber(got["CODEs.zip"])]
    b = ["# Strain in percent as the source gives it, stress in MPa.", "pull,strain_percent,stress_mpa"]
    b += [f"{n},{x:.3f},{y:.3f}" for n, x, y in polyethylene(got["s002.xlsx"])]
    for name, lines in (("rubber.csv", a), ("polyethylene.csv", b)):
        with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(x for x in f if x[0] != "#")]


def area(points):
    return sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(points, points[1:]))


def curves():
    """The curves as lists of (strain without unit, stress in MPa). The slack of the polyethylene is taken off."""
    out = {"rubber": [(r["stretch"] - 1, r["stress_mpa"]) for r in table("rubber.csv")]}
    rows = table("polyethylene.csv")
    for n in range(1, 6):
        c = [(r["strain_percent"] / 100, r["stress_mpa"]) for r in rows if r["pull"] == n]
        out[f"polyethylene-{n}"] = [(e - c[0][0] + c[0][1] / slope(c), s) for e, s in c]
    return out


def slope(c):
    """The steepest step of the first six readings, in MPa."""
    return max((b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(c[:6], c[1:6]))


def numbers(c):
    """Slope at the start in MPa, the first top, the stress and the strain of the last reading, the area in MJ/m3."""
    first = next(s for (_, s), (_, t) in zip(c, c[1:]) if t < s) if c[0][1] else None
    return slope(c), first, c[-1][1], c[-1][0], area(c)


def checks():
    """The numbers that the chapter prints."""
    c = curves()
    s, _, last, end, work = numbers(c["rubber"])
    assert round(s, 2) == 1.05 and round(last, 1) == 4.5 and round(end, 2) == 6.25 and round(work, 1) == 9.7
    s, first, last, end, work = numbers(c["polyethylene-1"])
    assert round(s) == 257 and round(first) == 10 and round(last) == 17 and round(end, 1) == 5.0 and round(work) == 56, (s, first, last, end, work)


def main():
    checks()
    for n, c in curves().items():
        s, first, last, end, work = numbers(c)
        print(f"{n}: slope {s:.3g} MPa, first top {first if first is None else round(first, 2)} MPa, last reading {last:.2f} MPa at a strain of {end:.3f}, area {work:.2f} MJ/m3")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        write(sys.argv[1])
    main()

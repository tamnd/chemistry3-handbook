#!/usr/bin/env python3
"""Nine spectra of stones with chromium from the Mineral Spectroscopy Server: get the files again and compare them with extract/spectra.csv.

usage:
  python3 -I fetch.py DIR       download the nine files to DIR and compare each row
  python3 -I fetch.py --check   check the file only, without the network
"""

import csv
import hashlib
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "http://minerals.gps.caltech.edu/FILES/Visible/"
FILES = {"ruby": "Corundum/ru1843.a", "ruby-27": "Corundum/corundum1843_27C.a", "ruby-300": "Corundum/corundum1843_300C.a",
         "ruby-600": "Corundum/corundum1843_600C.a", "emerald-a": "Beryl/Emerald_3570_a.asc", "emerald-c": "Beryl/Emerald_3570_c.asc",
         "spinel": "Spinel/sp1-6", "chrysoberyl-a": "Chrysoberyl/ch874.a", "chrysoberyl-b": "Chrysoberyl/ch874.b"}
NUMBER = re.compile(r"-?\d*\.\d+(?:[eE]-?\d+)?|-?\d+")


def rows():
    with open(os.path.join(HERE, "extract", "spectra.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def look(out):
    bad = 0
    for stone, name in FILES.items():
        path = os.path.join(out, name.replace("/", "_"))
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        with open(path, encoding="latin-1") as f:
            pairs = [NUMBER.findall(line)[:2] for line in f.read().splitlines()[2:]]
        there = {(f"{float(p[0]):.2f}", f"{float(p[1]):.4f}") for p in pairs if len(p) == 2}
        ours = [(r["wavelength_nm"], r["absorbance"]) for r in rows() if r["stone"] == stone]
        wrong = [p for p in ours if p not in there]
        print(f"{stone}: {len(ours)} rows, {len(wrong)} of them not in the file of the server")
        bad += len(wrong)
    return bad


def check():
    bad = 0
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (line.split() for line in f):
            if "/" not in name:
                continue
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    bad += 1
                    print(f"fault: {name}: the checksum differs")
    everything = rows()
    for stone in FILES:
        waves = [float(r["wavelength_nm"]) for r in everything if r["stone"] == stone]
        if len(waves) < 300 or waves != sorted(set(waves)):
            bad += 1
            print(f"fault: {stone}: too few rows, or the wavelengths do not rise")
    if not all(0 < float(r["absorbance"]) < 3 for r in everything):
        bad += 1
        print("fault: an absorbance that cannot be right")
    print(f"{len(everything)} rows of {len(FILES)} spectra")
    return bad


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    bad = check()
    if args[0] != "--check":
        bad += look(args[0])
    print(f"{bad} faults")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

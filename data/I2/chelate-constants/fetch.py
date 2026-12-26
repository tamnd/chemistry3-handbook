#!/usr/bin/env python3
"""The constants of I2 Chapter 11, taken out of three open files of the program PHREEQC (U.S. Geological Survey).

usage:
  python3 -I fetch.py DIR       download the three files to DIR (a file that is there already is used) and write extract/constants.csv
  python3 -I fetch.py --check   check the files of this folder only, without the network
"""

import csv
import hashlib
import io
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://raw.githubusercontent.com/usgs-coupled/phreeqc3/master/database/"
FILES = ("minteq.v4.dat", "llnl.dat", "sit.dat")
METALS = {"Mg2+": "Mg+2", "Ca2+": "Ca+2", "Sr2+": "Sr+2", "Ba2+": "Ba+2", "Mn2+": "Mn+2", "Fe2+": "Fe+2", "Fe3+": "Fe+3", "Co2+": "Co+2", "Ni2+": "Ni+2", "Cu2+": "Cu+2",
          "Zn2+": "Zn+2", "Cd2+": "Cd+2"}
# the name in this book: donors for the metal, atoms in the ring that it closes (0: none), the names in the three files
LIGANDS = {
    "NH3": (1, 0, (None, "NH3", "NH3")), "CH3NH2": (1, 0, ("Methylamine", None, None)), "en": (2, 5, ("Ethylenediamine", None, None)),
    "acetate": (1, 0, ("Acetate-", None, None)), "glycine": (2, 5, ("Glycine-", None, None)), "NTA": (4, 5, ("Nta-3", None, "Nta-3")),
    "EDTA": (6, 5, ("Edta-4", None, "Edta-4")), "oxalate": (2, 5, (None, None, "Ox-2")), "malonate": (2, 6, (None, None, "Malonate-2")),
    "succinate": (2, 7, (None, None, "Succinat-2")), "adipate": (2, 9, (None, None, "Adipate-2"))}


def lines_of(text, section):
    """All reactions of one section: name (for a solid), left side, right side, and the words that follow."""
    out, on, name = [], False, ""
    for line in text.split("\n"):
        s = line.strip()
        if re.match(r"^[A-Z_]{5,}$", s):
            on = s == section
        elif on and s:
            if not line[0].isspace() and "=" not in line and not s.startswith("#"):
                name = s
            elif "=" in s and not s.startswith("#") and not re.match(r"(log|delta|-)", s):
                left, right = s.split("=", 1)
                out.append([name, left, right.split("#")[0], ""])
            elif out:
                out[-1][3] += " " + s
    return out


def side(text):
    """'2 H+ + F- + Cu+2' as {'H+': 2, 'F-': 1, 'Cu+2': 1}."""
    got = {}
    for part in re.split(r"\s\+\s", " " + text.strip() + " "):
        m = re.match(r"^\s*([\d.]+)?\s*(\S+)\s*$", part)
        if not m:                               # a line with a minus sign: no such line is asked for
            return {}
        got[m[2]] = got.get(m[2], 0) + float(m[1] or 1)
    return got


def number(pattern, words):
    m = re.search(pattern, words)
    return m[1] if m else ""


def values(words):
    """log K, heat in kJ/mol, ionic strength and temperature of the measurement, first source."""
    m = re.search(r"delta_[hH]\s+(\S+)\s*(kJ|kcal)?", words)
    heat = float(m[1]) * (4.184 if m[2] == "kcal" else 1) if m else None
    return (float(number(r"log_k\s+(\S+)", words) or 0), heat, number(r"strength:\s*([\d.]+)", words), number(r"strength:\s*[\d.]+\s+([\d.]+)", words),
            number(r"log K source:\s*([^#]*?)\s*(?:#|$)", words) or number(r"log_k\s+\S+\s+#\s*(\d\d\w+/\w+)", words))


def find(rows, want, free=()):
    """The reaction whose left side is exactly `want`."""
    for _, left, right, words in rows:
        if side(left) == want and not any(f in right for f in free):
            return values(words)
    return None


def constants(texts):
    out = []
    for i, name in enumerate(FILES):
        rows = lines_of(texts[name], "SOLUTION_SPECIES")
        for ligand, (donors, ring, words) in LIGANDS.items():
            if words[i] is None:
                continue
            for metal, sign in METALS.items():
                for n in range(1, 7):
                    got = find(rows, {sign: 1, words[i]: n})
                    if got is None:
                        continue
                    k, heat, strength, celsius, source = got
                    # a heat of 0 stands for "no heat known" in the first file
                    out.append([metal, ligand, n, donors, ring, name, f"{k:.4g}", f"{heat:.1f}" if heat else "", strength, celsius, source])
    return ["metal", "ligand", "number", "donors", "ring", "file", "log_beta", "heat_kj_per_mol", "measured_at_strength", "measured_at_celsius", "first_source"], out


TABLES = {"constants.csv": constants}


def build(out):
    texts = {}
    for name in FILES:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + name, headers={"User-Agent": "handbook-fetch/1.0"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(2)
        with open(path, encoding="latin-1") as f:
            texts[name] = f.read()
    sums = [(os.path.join(out, n), n) for n in FILES]
    for name, make in TABLES.items():
        head, rows = make(texts)
        buffer = io.StringIO()
        csv.writer(buffer, lineterminator="\n").writerows([head] + rows)
        path = os.path.join(HERE, "extract", name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(buffer.getvalue())
        sums.append((path, "extract/" + name))
        print(f"{name}: {len(rows)} rows")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
        for path, name in sums:
            with open(path, "rb") as g:
                f.write(f"{hashlib.sha256(g.read()).hexdigest()}  {name}\n")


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
    with open(os.path.join(HERE, "extract", "constants.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len({(r["metal"], r["ligand"], r["number"], r["file"]) for r in rows}) != len(rows) or not all(-3 < float(r["log_beta"]) < 30 for r in rows):
        bad += 1
        print("fault: a row twice, or a constant that cannot be right")
    print(f"{len(rows)} constants")
    return bad


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        build(args[0])
    bad = check()
    print("no fault" if not bad else f"{bad} faults")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

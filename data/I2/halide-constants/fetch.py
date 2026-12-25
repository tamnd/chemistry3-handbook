#!/usr/bin/env python3
"""The constants of I2 Chapter 9, taken out of three open files of the program PHREEQC (U.S. Geological Survey).

usage:
  python3 -I fetch.py DIR       download the three files to DIR (a file that is there already is used) and write extract/*.csv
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
FILES = ("minteq.v4.dat", "wateq4f.dat", "llnl.dat")
HALIDES = ("F", "Cl", "Br", "I")
METALS = {"Na+": "Na+", "Mg2+": "Mg+2", "Ca2+": "Ca+2", "Al3+": "Al+3", "Cr3+": "Cr+3", "Mn2+": "Mn+2", "Fe2+": "Fe+2", "Fe3+": "Fe+3", "Co2+": "Co+2",
          "Ni2+": "Ni+2", "Cu+": "Cu+", "Cu2+": "Cu+2", "Zn2+": "Zn+2", "Pd2+": "Pd+2", "Ag+": "Ag+", "Cd2+": "Cd+2", "Sn2+": "Sn+2", "Hg2+": "Hg+2",
          "Pb2+": "Pb+2"}
# in minteq.v4.dat these three metals are written as a hydroxide: the line that frees the ion is taken away
FROM = {"Hg2+": ("Hg(OH)2", 2, 2), "Sn2+": ("Sn(OH)2", 2, 2), "Cr3+": ("Cr(OH)2+", 2, 2)}
# solids of two kinds for one metal: (oxide or hydroxide, number of metal atoms, number of H+), (sulfide, number of metal atoms, number of HS-)
SOLIDS = {
    "Mn2+": (("Pyrochroite",), ("MnS(grn)",)), "Fe2+": (("Fe(OH)2",), ("Mackinawite",)), "Co2+": (("CoO",), ("CoS(beta)",)),
    "Ni2+": (("Bunsenite",), ("NiS(beta)",)), "Cu2+": (("Tenorite",), ("Covellite",)), "Zn2+": (("Zincite",), ("Sphalerite",)),
    "Ag+": (("Ag2O",), ("Acanthite",)), "Cd2+": (("Monteponite",), ("Greenockite",)), "Sn2+": (("SnO",), ("SnS",)),
    "Hg2+": (("Montroydite",), ("Cinnabar",)), "Pb2+": (("Litharge",), ("Galena",))}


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
            number(r"log K source:\s*([^#]*?)\s*(?:#|$)", words))


def find(rows, want, free=()):
    """The reaction whose left side is exactly `want`."""
    for _, left, right, words in rows:
        if side(left) == want and not any(f in right for f in free):
            return values(words)
    return None


def halides(texts):
    out = []
    for name in FILES:
        rows = lines_of(texts[name], "SOLUTION_SPECIES")
        for metal, sign in METALS.items():
            for x in HALIDES:
                how = "as printed"
                got = find(rows, {sign: 1, x + "-": 1})
                if got is None and name == FILES[0] and metal in FROM:
                    base, protons, _ = FROM[metal]
                    all_, free = find(rows, {base: 1, "H+": protons, x + "-": 1}, ("OH",)), find(rows, {base: 1, "H+": protons}, ("(OH)",))
                    if all_:
                        how = f"minus {base} + {protons} H+"
                        # a heat of 0 stands for "no heat known" in this file
                        heat = all_[1] - free[1] if all_[1] and free[1] else None
                        got = (all_[0] - free[0], heat) + all_[2:]
                if got is None:
                    continue
                k, heat, strength, celsius, source = got
                out.append([metal, x, name, f"{k:.3f}", f"{heat:.1f}" if heat else "", strength, celsius, source, how])
    return ["metal", "halide", "file", "log_k1", "heat_kj_per_mol", "measured_at_strength", "measured_at_celsius", "first_source", "how"], out


def donors(texts):
    rows = lines_of(texts[FILES[0]], "SOLUTION_SPECIES")
    acid = {"NH4+": None}
    for _, left, right, words in rows:
        if side(left) == {"NH4+": 1} and side(right) == {"NH3": 1, "H+": 1}:
            acid["NH4+"] = values(words)[0]
    out = []
    for metal, sign in METALS.items():
        base = FROM.get(metal)
        free = find(rows, {base[0]: 1, "H+": base[1]}, ("(OH)",))[0] if base else 0
        o = find(rows, {base[0]: 1, "H+": base[1], "Acetate-": 1} if base else {sign: 1, "Acetate-": 1})
        n = find(rows, {base[0]: 1, "H+": base[1] - 1, "NH4+": 1} if base else {sign: 1, "NH4+": 1})
        if o:
            out.append([metal, "acetate", "O", f"{o[0] - free:.3f}", o[2], o[3], o[4]])
        if n:
            out.append([metal, "ammonia", "N", f"{n[0] - free - acid['NH4+']:.3f}", n[2], n[3], n[4]])
    return ["metal", "ligand", "donor", "log_k1", "measured_at_strength", "measured_at_celsius", "first_source"], out


def solids(texts):
    rows = {r[0]: r for r in lines_of(texts[FILES[0]], "PHASES")}
    out = []
    for metal, ((oxide,), (sulfide,)) in SOLIDS.items():
        o, s = rows[oxide], rows[sulfide]
        no = next(v for k, v in side(o[2]).items() if k not in ("H2O",))          # metal atoms in one formula
        ns = side(s[2])
        ns = next(v for k, v in ns.items() if k not in ("HS-", "H2O"))
        # brought to one metal atom each, then the sulfide line is taken away: oxide + H+ + HS- = sulfide + water
        ko, ks = values(o[3])[0], values(s[3])[0]
        out.append([metal, oxide, f"{ko:.3f}", f"{no:g}", sulfide, f"{ks:.3f}", f"{ns:g}"])
    return ["metal", "oxide", "oxide_log_k", "oxide_metal_atoms", "sulfide", "sulfide_log_k", "sulfide_metal_atoms"], out


TABLES = {"halides.csv": halides, "donors.csv": donors, "solids.csv": solids}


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
    with open(os.path.join(HERE, "extract", "halides.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len({(r["metal"], r["halide"], r["file"]) for r in rows}) != len(rows) or not all(-5 < float(r["log_k1"]) < 20 for r in rows):
        bad += 1
        print("fault: a pair twice, or a constant that cannot be right")
    print(f"{len(rows)} constants of halides")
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

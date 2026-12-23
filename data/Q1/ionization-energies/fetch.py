"""Ask the NIST database for the ionization energies and the levels of helium of the data set ionization-energies, compare them,
and check the numbers of the chapter "Spin and Pauli".

A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database.

usage:
  python3 -I fetch.py DIR      ask the database again, write its answers to DIR, compare them, then check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-23.
"""

import csv
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://physics.nist.gov/cgi-bin/ASD/"
SPECTRA = {"first": "H-Ar I", "helium": "He I-II", "lithium": "Li I-III", "beryllium": "Be I-IV", "boron": "B I-V", "magnesium": "Mg I-XII"}
RYDBERG = 13.605693                                     # eV

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def crowd(z, n):
    """The energy in eV of n electrons in one 1s orbital around the charge z, with the best exponent."""
    return -n * (z - 5 / 16 * (n - 1)) ** 2 * RYDBERG


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    p = {}
    for r in read("ionization.csv"):
        p.setdefault(r["symbol"], []).append(float(r["energy_eV"]))
    lv = {r["configuration"] + " " + r["term"]: float(r["level_eV"]) for r in read("helium-levels.csv")}
    out = {"first of Li": p["Li"][0]}
    for z, s in ((2, "He"), (3, "Li"), (4, "Be")):
        out["all of " + s] = sum(p[s])
        out["model of " + s] = -crowd(z, z)
        out["too high, " + s] = 100 * (-crowd(z, z) / sum(p[s]) - 1)
    for z, s in ((3, "Li"), (4, "Be"), (12, "Mg")):
        out["last two of " + s] = sum(p[s][-2:])
        out["model of the last two of " + s] = -crowd(z, 2)
        out["last of " + s + ", model"] = z * z * RYDBERG
    for s in ("Li", "Be", "Mg"):
        for i, (a, b) in enumerate(zip(p[s], p[s][1:]), 1):
            out[f"jump {i} of {s}"] = b / a
    out["triplet"] = lv["1s.2s 3S"] - sum(p["He"])
    out["singlet"] = lv["1s.2s 1S"] - sum(p["He"])
    out["gap"] = lv["1s.2s 1S"] - lv["1s.2s 3S"]
    return out


PRINTED = {
    "first of Li": 5.39, "all of He": 79.005, "all of Li": 203.486, "all of Be": 399.149, "model of He": 77.5, "model of Li": 230.2,
    "model of Be": 510.4, "too high, He": -2, "too high, Li": 13, "too high, Be": 28, "last two of Li": 198.1, "last two of Be": 371.6,
    "model of the last two of Li": 196.5, "model of the last two of Be": 370.0, "last two of Mg": 3724.5, "model of the last two of Mg": 3717,
    "last of Mg, model": 1959, "jump 1 of Li": 14, "jump 1 of Be": 2.0, "jump 2 of Be": 8.5, "jump 3 of Be": 1.4,
    "triplet": -59.19, "singlet": -58.39, "gap": 0.796,
}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:32} {value:12.4f}")
        if name in PRINTED:
            digits = len(str(PRINTED[name]).partition(".")[2])
            if round(value, digits) != PRINTED[name]:
                faults.append(name)
                print(f"fault: {name} is {value:.4f}, the chapter prints {PRINTED[name]}")
    print(f"{len(got)} numbers were computed again, {len(PRINTED)} of them stand in the chapter")


def ask(page, form):
    request = urllib.request.Request(PAGE + page + "?" + urllib.parse.urlencode(form), headers={"User-Agent": "chemistry3 data check"})
    with urllib.request.urlopen(request, timeout=300) as r:
        return r.read().decode("utf-8")


def table(text):
    return [[x.strip().strip('"') for x in line.split("\t")] for line in text.splitlines()]


def fetch(out):
    os.makedirs(out, exist_ok=True)
    form = {"submit": "Retrieve Data", "units": 1, "format": 3, "order": 0, "at_num_out": "on", "sp_name_out": "on", "e_out": 0, "unc_out": 1}
    levels = {"spectrum": "He I", "submit": "Retrieve Data", "units": 1, "format": 3, "output": 0, "page_size": 15, "multiplet_ordered": 0,
              "conf_out": "on", "term_out": "on", "level_out": "on", "unc_out": 1, "j_out": "on", "temp": ""}
    new = {}
    for name, spectra in SPECTRA.items():
        path = os.path.join(out, name + ".txt")
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(ask("ie.pl", {**form, "spectra": spectra}))
        with open(path, encoding="utf-8") as f:
            for r in table(f.read()):
                if r[0].isdigit():
                    new[r[1]] = next(x for x in r[2:] if "." in x)
    for r in read("ionization.csv"):
        name = r["symbol"] + " " + r["stage"]
        if new.get(name) != r["energy_eV"]:
            faults.append(name)
            print("fault:", name, "was", r["energy_eV"], "and is now", new.get(name))
    path = os.path.join(out, "helium-levels.txt")
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(ask("energy1.pl", levels))
    with open(path, encoding="utf-8") as f:
        got = {(r[0], r[1], r[2]): next((x for x in r[3:] if "." in x), "") for r in table(f.read()) if len(r) > 4}
    for r in read("helium-levels.csv"):
        key = (r["configuration"], r["term"], r["J"])
        if got.get(key) != r["level_eV"]:
            faults.append(key)
            print("fault:", key, "was", r["level_eV"], "and is now", got.get(key))
    print(len(new), "ionization energies and", len(got), "levels came back")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    print("faults:", len(faults))
    sys.exit(1 if faults else 0)

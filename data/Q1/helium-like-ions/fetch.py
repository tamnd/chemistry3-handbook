"""Ask the NIST database for the ionization energies and the levels of the data set helium-like-ions, compare them,
and check the numbers of the chapter "Helium".

A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database.

usage:
  python3 -I fetch.py DIR      ask the database again, write its answers to DIR, compare them, then check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-23.
"""

import csv
import math
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://physics.nist.gov/cgi-bin/ASD/"
HARTREE = 27.211386                                     # eV
HC = 1239.842                                           # eV nm

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def formula(z):
    """The ionization energy in eV of two electrons in one cloud with the best size, (Z - 5/16)^2 - Z^2/2 in hartree."""
    return ((z - 5 / 16) ** 2 - z * z / 2) * HARTREE


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    pair = {int(r["z"]): float(r["ionization_eV"]) for r in read("ions.csv")}
    one = {int(r["z"]): float(r["ionization_eV"]) for r in read("one-electron.csv")}
    out = {"both electrons of He": pair[2] + one[2], "the same in hartree": (pair[2] + one[2]) / HARTREE}
    for z, e in pair.items():
        out[f"formula {z}"] = formula(z)
        out[f"rest {z}"] = e - formula(z)
        out[f"root {z}"] = math.sqrt(2 * e / HARTREE)
        out[f"one electron, rest {z}"] = one[z] - z * z * HARTREE / 2
    out["formula 1"] = formula(1)
    levels = {}
    for r in read("helium-levels.csv"):
        levels.setdefault(r["configuration"][3:] + r["term"][0] if r["configuration"] != "1s2" else "1s2", []).append(float(r["level_eV"]))
    lv = {k: sum(v) / len(v) for k, v in levels.items()}
    for low, high in (("2s3", "3p3"), ("2p3", "4d3"), ("2p1", "4d1"), ("2s1", "3p1"), ("2p3", "3d3"), ("2p1", "3d1"), ("2p3", "3s3"), ("2p3", "4s3")):
        out[f"line {low} {high}"] = HC / (lv[high] - lv[low])
    for low, high in ((3, 4), (4, 6), (4, 8)):
        out[f"line of the ion {low} {high}"] = HC / (one[2] * (1 / low ** 2 - 1 / high ** 2))
    return out


PRINTED = {
    "both electrons of He": 79.005, "the same in hartree": 2.9034, "formula 1": -0.74,
    "formula 2": 23.07, "formula 3": 74.09, "formula 4": 152.32, "formula 5": 257.76, "formula 6": 390.42, "formula 7": 550.29,
    "formula 8": 737.36, "formula 10": 1193.16, "formula 20": 5104.79,
    "rest 2": 1.52, "rest 3": 1.55, "rest 4": 1.58, "rest 5": 1.61, "rest 6": 1.67, "rest 7": 1.78, "rest 8": 1.96, "rest 10": 2.65, "rest 20": 24.07,
    "root 2": 1.344, "root 3": 2.358, "root 4": 3.363, "root 5": 4.366, "root 6": 5.368, "root 7": 6.370, "root 8": 7.372, "root 10": 9.375, "root 20": 19.416,
    "one electron, rest 2": 0, "one electron, rest 10": 1.6, "one electron, rest 20": 27.6,
    "line 2s3 3p3": 389, "line 2p3 4d3": 447, "line 2p1 4d1": 492, "line 2s1 3p1": 502, "line 2p3 3d3": 588, "line 2p1 3d1": 668, "line 2p3 3s3": 707,
    "line of the ion 3 4": 469, "line of the ion 4 6": 656, "line of the ion 4 8": 486,
}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:32} {value:12.4f}")
        if name in PRINTED:
            digits = len(str(PRINTED[name]).partition(".")[2]) if isinstance(PRINTED[name], float) else 0
            if abs(round(value, digits) - PRINTED[name]) > 1e-9:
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
    jobs = {"he-like.txt": ("ie.pl", {**form, "spectra": "He-like"}), "h-like.txt": ("ie.pl", {**form, "spectra": "H-like"}), "helium-levels.txt": ("energy1.pl", levels)}
    new = {}
    for name, (page, what) in jobs.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(ask(page, what))
        with open(path, encoding="utf-8") as f:
            new[name] = table(f.read())
    for mine, theirs in (("ions.csv", "he-like.txt"), ("one-electron.csv", "h-like.txt")):
        got = {r[0]: (r[3], "yes" if r[2] == "" else "no") for r in new[theirs] if r[0].isdigit()}
        for r in read(mine):
            if got.get(r["z"]) != (r["ionization_eV"], r["measured"]):
                faults.append((mine, r["z"]))
                print("fault:", mine, r, "is now", got.get(r["z"]))
    got = {(r[0], r[1], r[2]): r[4] for r in new["helium-levels.txt"] if len(r) > 5}
    for r in read("helium-levels.csv"):
        key = (r["configuration"], r["term"], r["J"])
        if got.get(key) != r["level_eV"]:
            faults.append(key)
            print("fault:", key, "was", r["level_eV"], "and is now", got.get(key))
    print("the database answered three times")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    print("faults:", len(faults))
    sys.exit(1 if faults else 0)

#!/usr/bin/env python3
"""Fetch the source of the data set nitrogen-ion and check the numbers.

K. P. Huber and G. Herzberg, "Constants of Diatomic Molecules", in the NIST Chemistry WebBook: N2 and three states of N2+, H2 and
H2+, CO and HCl. The states of CO+ and the shares of the lines of water are typed from two public papers.

usage:
  python3 -I fetch.py DIR           download the pages to DIR (or read them, if they are there), read the states, and compare them
                                    with extract/states.csv
  python3 -I fetch.py --write DIR   the same, and write extract/states.csv and extract/lines.csv
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-25.

A line is the step from the lowest vibration of the molecule to a vibration of the ion. Its place is computed from the ionization
energy and the constants of the state. The checks compare two of these places with measured lines of light.
"""

import csv
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/cbook.cgi?ID={}&Units=SI&Mask=1000"
PAGES = {"N2": "C7727379", "N2+": "C13966046", "H2": "C1333740", "H2+": "C12184906", "CO": "C630080", "HCl": "C7647010"}
WANTED = {"N2": ("X",), "N2+": ("X", "A", "B"), "H2": ("X",), "H2+": ("X",), "CO": ("X",), "HCl": ("X",)}
IE = {"N2": 15.581, "CO": 14.0142}                   # eV, the evaluated values of the WebBook
CM = 1.239841984e-4                                  # eV for 1 per centimetre
HEAD = ["species", "state", "Te_per_cm", "we_per_cm", "wexe_per_cm", "re_pm"]
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.6g}, want {want:.6g} within {tol:g}")


def number(cell):
    return re.match(r"-?\d*\.?\d+", re.sub(r"(?<=\d) (?=\d)", "", cell))[0]


def read_page(species, path):
    """The rows of the wanted states. The marks and letters behind a number are left out."""
    with open(path, encoding="utf-8", errors="replace") as f:
        page = f.read()
    out = {}
    for row in re.findall(r"<tr\b.*?</tr>", page, re.S | re.I):
        cells = [re.sub(r"\s+", " ", re.sub(r"<sup>.*?</sup>|<a\b.*?</a>", "", c, flags=re.S | re.I)) for c in
                 re.findall(r"<t[dh]\b.*?</t[dh]>", row, re.S | re.I)]
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in cells]
        name = re.match(r"([A-Za-z]'?)\s*(?:\d|&#|$)", cells[0]) if len(cells) > 10 else None
        if name and name[1] in WANTED[species] and name[1] not in out:
            out[name[1]] = [species, name[1], number(cells[1]), number(cells[2]), number(cells[3]),
                            f"{100 * float(number(cells[10])):.4f}".rstrip("0").rstrip(".")]
    return [out[s] for s in WANTED[species]]


def rows(name, folder="extract"):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lines(states):
    """The first four lines of each band of N2+ and of CO+: the state, the number of the step, and the place in eV."""
    at = {(r["species"], r["state"]): {k: float(r[k]) for k in HEAD[2:]} for r in states}

    def term(s, v):
        return s["Te_per_cm"] + s["we_per_cm"] * (v + 0.5) - s["wexe_per_cm"] * (v + 0.5) ** 2

    return [[ion, state, v, f"{IE[ion[:-1]] + CM * (term(at[ion, state], v) - term(at[ion, 'X'], 0)):.3f}"]
            for ion in ("N2+", "CO+") for state in "XAB" for v in range(4)]


def write(name, head, body):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
        f.write("\n".join(",".join(map(str, r)) for r in [head, *body]) + "\n")


def main():
    args = sys.argv[1:]
    typed = rows("typed-states.csv")
    if typed != rows("typed-states.csv", "typed-again"):
        fault("the two typings of the states of CO+ differ")
    if rows("water-shares.csv") != rows("water-shares.csv", "typed-again"):
        fault("the two typings of the shares of water differ")
    if "--check" not in args:
        folder = [a for a in args if a[0] != "-"][0]
        os.makedirs(folder, exist_ok=True)
        got = []
        for species, code in PAGES.items():
            path = os.path.join(folder, code + ".html")
            if not os.path.exists(path):
                request = urllib.request.Request(URL.format(code), headers={"User-Agent": "chem-handbook-check/1.0"})
                with urllib.request.urlopen(request, timeout=60) as answer, open(path, "wb") as f:
                    f.write(answer.read())
                time.sleep(5)
            got += read_page(species, path)
        got += [[r[k] for k in HEAD] for r in typed]
        if "--write" in args:
            write("states.csv", HEAD, got)
            write("lines.csv", ["ion", "state", "v", "place_eV"], lines([dict(zip(HEAD, r)) for r in got]))
        if got != [[r[k] for k in HEAD] for r in rows("states.csv")]:
            fault("the pages and extract/states.csv differ")
    states = rows("states.csv")
    if [list(map(str, r)) for r in lines(states)] != [list(r.values()) for r in rows("lines.csv")]:
        fault("extract/lines.csv does not follow from extract/states.csv")
    place = {(r["ion"], r["state"], r["v"]): float(r["place_eV"]) for r in rows("lines.csv")}
    # the light that N2+ gives out from B to X, 391.4 nm, and the limits of two rows of lines of CO, 133432 and 158664 per centimetre
    near("N2+ B to X", place["N2+", "B", "0"] - place["N2+", "X", "0"], 1239.841984 / 391.4 / 1.00028, 0.005)
    near("CO+ A", place["CO+", "A", "0"], 133432 * CM, 0.01)
    near("CO+ B", place["CO+", "B", "0"], 158664 * CM, 0.01)
    total = sum(float(r["share"]) for r in rows("water-shares.csv"))
    near("the shares of the lines of water", total, 1.0, 0.012)
    print("faults:", len(faults)) if faults else print("ok")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Fetch the source of the data set ion-lengths and check the numbers.

K. P. Huber and G. Herzberg, "Constants of Diatomic Molecules", in the NIST Chemistry WebBook: seven states of the ions N2+
and O2+, and the lowest states of N2 and O2.

usage:
  python3 -I fetch.py DIR           download the four pages to DIR (or read them, if they are there), read the states, and
                                    compare them with extract/states.csv
  python3 -I fetch.py --write DIR   the same, and write extract/states.csv and extract/lines.csv
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-23.

The energy of a line is the energy between the lowest vibrations: the ionization energy of the molecule, and the height of the
state of the ion over its lowest state, both with their half steps of vibration. The checks compare the heights with lines of
light that go from one state of the ion to another, which the pages give as well.
"""

import csv
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/cbook.cgi?ID={}&Units=SI&Mask=1000"
PAGES = {"N2": "C7727379", "N2+": "C13966046", "O2": "C7782447", "O2+": "C12185078"}
WANTED = {"N2": ("X",), "N2+": ("X", "A", "B"), "O2": ("X",), "O2+": ("X", "a", "A", "b")}
IE = {"N2": 15.581, "O2": 12.0697}                  # eV, the evaluated values of the WebBook
CM = 1.239841984e-4                                 # eV for 1 per centimetre
LINES = (("a", "N2", "X"), ("b", "N2", "A"), ("c", "N2", "B"), ("d", "O2", "X"), ("e", "O2", "a"), ("f", "O2", "A"),
         ("g", "O2", "b"))
HEAD = ["species", "state", "Te_per_cm", "we_per_cm", "wexe_per_cm", "re_pm"]
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.6g}, want {want:.6g} within {tol:g}")


def number(cell):
    return re.match(r"-?\d*\.?\d+", cell)[0]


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


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lines(states):
    """The seven lines: the energy in eV and the length of the bond in the ion in pm."""
    at = {(r["species"], r["state"]): {k: float(r[k]) for k in HEAD[2:]} for r in states}

    def half_step(s):
        return s["we_per_cm"] / 2 - s["wexe_per_cm"] / 4

    out = []
    for name, molecule, state in LINES:
        ion, low = at[molecule + "+", state], at[molecule + "+", "X"]
        height = 0.0 if state == "X" else ion["Te_per_cm"] + half_step(ion) - half_step(low)
        out.append([name, molecule, state, f"{IE[molecule] + height * CM:.2f}", f"{ion['re_pm'] + 1e-9:.2f}"])
    return out


def write(name, head, body):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
        f.write("\n".join(",".join(r) for r in [head, *body]) + "\n")


def check():
    states, printed = rows("states.csv"), rows("lines.csv")
    if [(r["species"], r["state"]) for r in states] != [(m, s) for m in PAGES for s in WANTED[m]]:
        fault("the nine states are not all there")
        return
    ours = lines(states)
    if [list(r.values()) for r in printed] != ours:
        fault(f"lines.csv and states.csv differ: {ours}")
    energy = {r[0]: float(r[3]) for r in ours}
    # lines of light between two states of the ion, per centimetre, from the same pages
    near("N2+, A to X", (energy["b"] - energy["a"]) / CM, 9015.57, 90)
    near("N2+, B to X", (energy["c"] - energy["a"]) / CM, 25566.04, 90)
    near("O2+, b to a", (energy["g"] - energy["e"]) / CM, 16666.74, 90)
    near("O2+, A to X", (energy["f"] - energy["d"]) / CM, 40068.1 + 197.3 / 2, 120)
    for r in printed:
        print(" ".join(r.values()))


def main(args):
    put = args[:1] == ["--write"]
    args = args[1:] if put else args
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        found = []
        for species, key in PAGES.items():
            path = os.path.join(args[0], key + ".html")
            if not os.path.exists(path):
                asked = urllib.request.Request(URL.format(key), headers={"User-Agent": "handbook-fetch/1.0"})
                with urllib.request.urlopen(asked, timeout=60) as r, open(path, "wb") as f:
                    f.write(r.read())
                time.sleep(5)                       # robots.txt asks for five seconds
            found += read_page(species, path)
        if put:
            write("states.csv", HEAD, found)
            write("lines.csv", ["line", "molecule", "state_of_ion", "energy_eV", "length_pm"], lines(rows("states.csv")))
        if [list(r.values()) for r in rows("states.csv")] != found:
            fault("the pages and extract/states.csv differ")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

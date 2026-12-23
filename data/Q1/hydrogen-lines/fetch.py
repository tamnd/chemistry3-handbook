"""Check the data set hydrogen-lines, and read the eight lines again from the source.

A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database, version 5.12.
The constants are the CODATA values of 2022.

usage:
  python3 -I fetch.py DIR      ask the Atomic Spectra Database for the lines, keep the answers in DIR, compare, then check
  python3 -I fetch.py --check  check the numbers only, without the network

The answers of the database are not kept in this folder, because its tables are Standard Reference Data.
Date of the first reading: 2026-12-23.
"""

import csv
import hashlib
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FORM = "https://physics.nist.gov/cgi-bin/ASD/lines1.pl?"
HARTREE = 27.211386245981                                # eV
HC = 1239.841984332                                      # eV nm
NUCLEUS = {"H": 1836.152673426, "D": 3670.482967655, "T": 5496.92153551}   # masses in units of the electron's mass
LAMP = {3: 656.470, 4: 486.274, 5: 434.173, 6: 410.294}  # the table "Four lines with no lamp"
CONSTANT = {"H": (109678.7, 109678.6, 109678.6, 109678.5), "D": (109708.9, 109708.7, 109708.6, 109708.6)}   # 1/cm
SHIFT = {3: 2.755, 4: 2.742, 5: 2.742, 6: 2.740}         # lambda_H / lambda_D - 1, times 10^-4
PART = {"mass": 3670.4, "shift": 2.7209, "rest": 4.8}      # from one fine part that was observed in both atoms
REST = {"H": (9, 10), "D": (10.5, 13.5)}                 # computed less measured, parts in a million, rounded in the text

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read():
    with open(os.path.join(HERE, "extract", "balmer.csv"), encoding="utf-8") as f:
        return {(row["atom"], int(row["n_upper"])): row for row in csv.DictReader(f)}


def read_part():
    with open(os.path.join(HERE, "extract", "red-line-one-part.csv"), encoding="utf-8") as f:
        return {row["atom"]: float(row["observed_nm"]) for row in csv.DictReader(f)}


def term(n):
    return 1 / 4 - 1 / n**2


def computed(atom, n):
    """The wavelength in nm from the constants, with the reduced mass."""
    return HC / (HARTREE / 2 / (1 + 1 / NUCLEUS[atom]) * term(n))


def near(name, got, printed, step):
    if abs(got - printed) > 0.51 * step:
        fault(f"{name}: {got:.6g}, the chapter prints {printed}")


def check():
    rows = read()
    if sorted(rows) != sorted((a, n) for a in "HD" for n in (3, 4, 5, 6)):
        fault("the table has other rows than the chapter")
    line = {key: float(row["wavelength_nm"]) for key, row in rows.items()}
    lab = {key: round(value, 4) for key, value in line.items()}        # the lab prints four places
    for n, value in LAMP.items():
        near(f"hydrogen, n = {n}", computed("H", n), value, 0.001)
    for atom, values in CONSTANT.items():
        for n, value in zip((3, 4, 5, 6), values):
            near(f"R of {atom}, n = {n}", 1e7 / lab[atom, n] / term(n), value, 0.1)
    for atom, (low, high) in REST.items():
        for n in (3, 4, 5, 6):
            rest = (computed(atom, n) / line[atom, n] - 1) * 1e6
            if not low - 0.5 <= rest <= high + 0.5:
                fault(f"{atom}, n = {n}: the rest is {rest:.1f} parts in a million")
    shift = {n: (lab["H", n] / lab["D", n] - 1) * 1e4 for n in (3, 4, 5, 6)}
    for n, value in SHIFT.items():
        near(f"shift, n = {n}", shift[n], value, 0.001)
    mean = sum(shift.values()) / 4
    near("mean shift", mean, 2.745, 0.001)
    mass = 1 / (1 / NUCLEUS["H"] - mean * 1e-4)
    near("mass of the heavy nucleus", mass, 3702, 1)
    near("ratio of the masses", mass / NUCLEUS["H"], 2.016, 0.001)
    part = read_part()
    ratio = part["H"] / part["D"]
    near("shift of one fine part", (ratio - 1) * 1e4, PART["shift"], 0.0001)
    near("mass from one fine part", 1 / ((1 + 1 / NUCLEUS["H"]) / ratio - 1), PART["mass"], 0.1)
    for atom, value in part.items():
        near(f"rest of one fine part of {atom}", (computed(atom, 3) / value - 1) * 1e6, PART["rest"], 0.1)
    near("red line of tritium", computed("T", 3), 656.232, 0.001)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for want, name in (row.split() for row in f if "/" in row):    # the others are the answers of the database
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    fault(f"{name} has another sum")
    print(f"{len(rows)} lines were compared with the constants of nature and with the chapter")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    rows = read()
    for atom in "HD":
        ask = {"spectra": f"{atom} I", "limits_type": 0, "low_w": 400, "upp_w": 700, "unit": 1, "de": 0, "format": 3,
               "line_out": 0, "remove_js": "on", "en_unit": 1, "output": 0, "bibrefs": 1, "page_size": 15,
               "show_obs_wl": 1, "show_calc_wl": 1, "unc_out": 1, "order_out": 0, "show_av": 3, "A_out": 0,
               "allowed_out": 1, "forbid_out": 1, "conf_out": "on", "term_out": "on", "enrg_out": "on", "J_out": "on",
               "submit": "Retrieve Data", "tsb_value": 0, "intens_out": "on"}
        request = urllib.request.Request(FORM + urllib.parse.urlencode(ask), headers={"User-Agent": "textbook-check/1.0"})
        with urllib.request.urlopen(request, timeout=120) as r:
            text = r.read().decode("utf-8", "replace")
        with open(os.path.join(out, f"lines-{atom}.txt"), "w", encoding="utf-8") as f:
            f.write(text)
        found = {}
        for cells in csv.reader(text.splitlines(), delimiter="\t"):
            if len(cells) > 12 and cells[9].strip() == "2" and cells[12].strip().isdigit():     # the row of the whole line
                found[int(cells[12])] = cells[2].strip()
        seen = [cells[0].strip() for cells in csv.reader(text.splitlines(), delimiter="\t")
                if [x.strip() for x in cells[9:15]] == ["2p", "2P*", "3/2", "3d", "2D", "5/2"]]
        if not seen or abs(float(seen[0]) - read_part()[atom]) > 1e-9:
            fault(f"the fine part of the red line of {atom}: the database has {seen}")
        for n in (3, 4, 5, 6):
            mine = rows[atom, n]["wavelength_nm"]
            if n not in found:
                fault(f"no line of {atom} with n = {n} in the answer")
            elif abs(float(found[n]) - float(mine)) > 1e-9:
                fault(f"{atom}, n = {n}: the database has {found[n]}, the table {mine}")
            else:
                print(atom, n, found[n], "agrees")
        time.sleep(5)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)

"""Fetch the sources of the data set halogen-spectra and check every number that the chapter takes from it.

Bands of Cl2, Br2 and I2: R. Atkinson and others, "Evaluated kinetic and photochemical data for atmospheric chemistry:
Volume III - gas phase reactions of inorganic halogens", Atmospheric Chemistry and Physics 7, 981-1191 (2007).
Band of Br2 from 510 nm on and at 420 nm: the evaluation of the Jet Propulsion Laboratory (2011), from the same atlas as the next.
Band of F2: R. K. Steunenberg and R. C. Vogel (1956), from the MPI-Mainz UV/VIS Spectral Atlas.
Atoms: NIST Chemistry WebBook, S. Rothe and others (2013), D. Leimbach and others (2020).

usage:
  python3 -I fetch.py DIR       download the paper and the two files of the atlas to DIR, compare them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --lab     print the numbers of the lab: the gaps and the forecasts for astatine

Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = "https://www.uv-vis-spectral-atlas-mainz.org/uvvis_data/cross_sections/"
FILES = {"acp-7-981-2007.pdf": "https://acp.copernicus.org/articles/7/981/2007/acp-7-981-2007.pdf",
         "f2-1956.txt": ATLAS + urllib.parse.quote("Halogens+mixed halogens/F2_SteunenbergVogel(1956)_298K_210-500nm.txt"),
         "br2-2011.txt": ATLAS + urllib.parse.quote("Halogens+mixed halogens/Br2_JPL-2010(2011)_298K_200-650nm(rec).txt")}
HC = 1239.84198                                          # eV nm
TOP = {"F2": 284.5, "Cl2": 330.0, "Br2": 415.0, "I2": 525.0}
GAP = {"F2": 4.36, "Cl2": 3.76, "Br2": 2.99, "I2": 2.36}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bands():
    """For each gas its curve: wavelength in nm and cross section in 1e-20 cm2."""
    out = {}
    for row in read("bands.csv"):
        out.setdefault(row["gas"], {})[float(row["wavelength_nm"])] = float(row["sigma_1e-20_cm2"])
    return out


def chlorine(w, kelvin=298.0):
    """The expression of the paper for Cl2, page 1157."""
    a = math.tanh(402.676 / kelvin)
    return math.sqrt(a) * (27.3 * math.exp(-99.0 * a * math.log(329.5 / w) ** 2)
                           + 0.932 * math.exp(-91.5 * a * math.log(406.5 / w) ** 2))


def line(xs, ys):
    """Slope and height at zero of the straight line of least squares."""
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return slope, my - slope * mx


def forecasts():
    """The gap of astatine in eV in four ways."""
    atoms = {row["element"]: row for row in read("atoms.csv")}
    period = [int(atoms[x]["period"]) for x in ("F", "Cl", "Br", "I")]
    price = [float(atoms[x]["ionization_eV"]) for x in ("F", "Cl", "Br", "I")]
    gap = [HC / TOP[g] for g in TOP]
    k, b = line(period, gap)
    m, n = line(price[1:], gap[1:])
    at = float(atoms["At"]["ionization_eV"])
    return {"line over the period": 6 * k + b, "last step once more": 2 * gap[3] - gap[2],
            "line over the ionization energy, Cl to I": m * at + n,
            "last step over the ionization energy": gap[3] + (gap[2] - gap[3]) / (price[2] - price[3]) * (at - price[3])}


def check(show=False):
    curve = bands()
    for gas, d in curve.items():
        top = max(d, key=d.get)
        if top != TOP[gas] or abs(HC / top - GAP[gas]) > 0.006:
            fault(f"the top of {gas} is at {top}, {HC / top:.3f} eV")
    for w, s in curve["Cl2"].items():
        if w >= 270 and abs(chlorine(w) - s) > 0.05 + 0.02 * s:
            fault(f"Cl2 at {w}: {s}, the expression of the paper gives {chlorine(w):.3f}")
    if not 26 < curve["Cl2"][330] / curve["Cl2"][420] < 28:
        fault("Cl2: 330 nm against 420 nm")
    if not 100 < curve["I2"][525] / curve["F2"][284.5] < 130:
        fault("I2 against F2")
    f = forecasts()
    if show:
        for gas, w in TOP.items():
            print(f"{gas:4}{w:7.1f} nm {HC / w:6.3f} eV")
        for name, e in f.items():
            print(f"{name:42}{e:6.2f} eV {HC / e:5.0f} nm")
    if not (1.6 < min(f.values()) and max(f.values()) < 1.9):
        fault("a forecast for astatine lies outside 1.6 to 1.9 eV")
    print(f"{sum(map(len, curve.values()))} points of {len(curve)} bands and {len(f)} forecasts were checked")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        if name in want and got != want[name]:
            fault(f"{name} has another sum than on the first day")
        print(name, got)
    for gas, name, slack in (("F2", "f2-1956.txt", 1e-3), ("Br2", "br2-2011.txt", 6e-3)):
        curve = bands()[gas]
        with open(os.path.join(out, name), encoding="utf-8", errors="replace") as f:
            for row in f:
                try:
                    w, s = map(float, row.split())
                except ValueError:
                    continue
                if w in curve and (gas == "F2" or w >= 350) and abs(curve[w] - s * 1e20) > slack * s * 1e20 + 1e-4:
                    fault(f"{gas} at {w}: {curve[w]} here, {s * 1e20} in the atlas")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--lab")
    sys.exit(1 if faults else 0)

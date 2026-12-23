"""Fetch the sources of the data set heats-i1, compute the Latimer lines and Frost maps of twelve elements and check them.

Gibbs energies: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical Thermodynamic
Properties", National Bureau of Standards Technical Note 270, parts 3 and 4 (1968 and 1969), with the list of revised
values at the end of part 8 (1981).

usage:
  python3 -I fetch.py DIR       download the three reports to DIR and check their sums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --lines   print the height and the Latimer potentials of each element

The height of a species on a Frost map is its Gibbs energy of formation from the element, water, hydrogen ions and
electrons, for one atom of the element, divided by the Faraday constant. "Acid" is pH 0 and "base" is pH 14, both at
25 °C and with all dissolved species at the standard state. The chapter cites single values of the edition of 1982, and
CITED has them. LINES has the potentials that the chapter prints; they come from those values.
Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-{}.pdf"
FILES = {f"nbstechnicalnote270-{p}.pdf": NOTE.format(p) for p in "348"}
CAL = 4.184                                             # J, the calorie of the source
F = 96.48533212                                         # kJ/mol for 1 V and one electron
CITED = {"H2O(l)": -237.129, "OH-(aq)": -157.244, "Cl-(aq)": -131.228, "Cl2(aq)": 6.94, "HClO(aq)": -79.9,
         "ClO-(aq)": -36.8, "HClO2(aq)": 5.9, "ClO2-(aq)": 17.2, "ClO3-(aq)": -7.95, "ClO4-(aq)": -8.52,
         "Br-(aq)": -103.96, "HBrO(aq)": -82.4, "BrO-(aq)": -33.4, "BrO3-(aq)": 18.60, "BrO4-(aq)": 118.1,
         "I-(aq)": -51.57, "HIO(aq)": -99.1, "IO-(aq)": -38.5, "IO3-(aq)": -128.0, "IO4-(aq)": -58.5,
         "H2O2(aq)": -134.03, "HO2-(aq)": -67.3, "NH4+(aq)": -79.31, "NH3(aq)": -26.50, "N2H5+(aq)": 82.5,
         "N2H4(aq)": 128.1, "N2O(g)": 104.20, "NO(g)": 86.55, "HNO2(aq)": -50.6, "NO2-(aq)": -32.2,
         "NO3-(aq)": -108.74, "SO4^2-(aq)": -744.53, "SO2(aq)": -300.676, "SO3^2-(aq)": -486.5, "H2S(aq)": -27.83,
         "HS-(aq)": 12.08, "H3PO4(aq)": -1142.54, "PO4^3-(aq)": -1018.7, "PH3(g)": 13.4, "MnO4-(aq)": -447.2,
         "MnO2(cr)": -465.14, "Mn2O3(cr)": -881.1, "Mn^2+(aq)": -228.1, "Fe^3+(aq)": -4.7, "Fe^2+(aq)": -78.90,
         "Tl^3+(aq)": 214.6, "Tl+(aq)": -32.40, "SnO2(cr)": -519.6, "Sn^2+(aq)": -27.2, "PbO2(cr)": -217.33,
         "Pb^2+(aq)": -24.43}                           # kJ/mol, single values of the edition of 1982
WIDER = {"NO3-(aq)": 2.7}                               # kJ/mol; the edition of 1982 changed nitrate by 2.6
LINES = {("Cl", "acid"): [1.226, 1.157, 1.673, 1.630, 1.360], ("Cl", "base"): [0.398, 0.271, 0.681, 0.420, 1.360],
         ("Br", "acid"): [1.744, 1.491, 1.604, 1.077], ("Br", "base"): [0.917, 0.536, 0.456, 1.077],
         ("I", "acid"): [1.589, 1.154, 1.431, 0.534], ("I", "base"): [0.761, 0.169, 0.403, 0.534],
         ("O", "acid"): [0.695, 1.763], ("O", "base"): [-0.065, 0.867],
         ("N", "acid"): [0.928, 1.036, 1.586, 1.769, -0.214, 1.250], ("Mn", "acid"): [1.700, 0.974, 1.485, -1.182],
         ("Fe", "acid"): [0.769, -0.409], ("Tl", "acid"): [1.280, -0.336], ("Sn", "acid"): [-0.094, -0.141],
         ("Pb", "acid"): [1.458, -0.127]}               # V, as the chapter prints them, from the high number to the low

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows():
    with open(os.path.join(HERE, "extract", "gibbs.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def heights(table, energy):
    """Per element and medium the points of the map, as (number, name, height in volts)."""
    water, ion = energy["H2O(l)"], energy["H2O(l)"] - energy["OH-(aq)"]          # ion: H+ at pH 14
    out = {}
    for row in table:
        if row["element"] == "H" or row["where"] == "water":
            continue
        number, name = int(row["number"]), row["species"]
        atoms, o, h = int(row["atoms"]), int(row["O"]), int(row["H"])
        for medium in ("acid", "base") if row["where"] == "both" else (row["where"],):
            free = 0.0 if row["element"] == "O" else o * water
            left = (0 if row["element"] == "O" else 2 * o) - h
            g = energy[name] - free + (left * ion if medium == "base" else 0.0)
            out.setdefault((row["element"], medium), []).append((number, name, g / atoms / F))
    for points in out.values():
        points.sort(reverse=True)
    return out


def steps(points):
    return [(a[2] - b[2]) / (a[0] - b[0]) for a, b in zip(points, points[1:])]


def check(show=False):
    table = rows()
    ours = {row["species"]: float(row["dfG_kcal"]) * CAL for row in table}
    for name, value in CITED.items():
        if abs(ours[name] - value) > WIDER.get(name, 0.45):
            fault(f"{name}: {ours[name]:.2f}, the edition of 1982 has {value}")
    old, new = heights(table, ours), heights(table, ours | CITED)
    for key, want in LINES.items():
        got, free = steps(new[key]), steps(old[key])
        if show:
            print(*key, " ".join(f"{n:+d} {name} {h:.3f};" for n, name, h in new[key]))
            print("   1982:", " ".join(f"{x:.3f}" for x in got), "  Technical Note:", " ".join(f"{x:.3f}" for x in free))
        if len(got) != len(want) or any(abs(a - b) > 0.0006 for a, b in zip(got, want)):
            fault(f"{key}: the line comes out as {[round(x, 3) for x in got]}, the chapter prints {want}")
        if any(abs(a - b) > 0.02 for a, b in zip(got, free)):
            fault(f"{key}: the Technical Note gives {[round(x, 3) for x in free]}")
    if show:
        for key in new.keys() - LINES.keys():
            print(*key, " ".join(f"{n:+d} {name} {h:.3f};" for n, name, h in new[key]))
    print(f"{len(table)} species, {len(LINES)} lines and {len(new)} maps were computed")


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


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1].startswith("-") and sys.argv[1] not in ("--check", "--lines"):
        sys.exit(__doc__)
    if not sys.argv[1].startswith("-"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--lines")
    sys.exit(1 if faults else 0)

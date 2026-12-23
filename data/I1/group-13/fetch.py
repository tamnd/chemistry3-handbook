"""Fetch the sources of the data set group-13, build the numbers of the chapter "Boron and Aluminium" and check them.

Heats, Gibbs energies and entropies: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical
Thermodynamic Properties", National Bureau of Standards Technical Note 270-3 (1968).
Constants of the dissolved ions of aluminium: the database phreeqc.dat of the program PHREEQC, U.S. Geological Survey.
Boron trifluoride with a giver: G. Venter, dissertation, University of Stellenbosch (2005), typed in from Table 2.1 and page 12.
Prices and mines: U.S. Geological Survey, Scientific Investigations Report 2012-5188 and Mineral Commodity Summaries 2025.

usage:
  python3 -I fetch.py DIR      download the four files to DIR and check their sums, then check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too
  python3 -I fetch.py --compute  compute the five molecules again and write their two tables; needs numpy, scipy and pyscf

Date of the first download: 2026-12-23. The file phreeqc.dat is the newest one of its branch, so its sum may change.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"nbstechnicalnote270-3.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf",
         "sir2012-5188.pdf": "https://pubs.usgs.gov/sir/2012/5188/sir2012-5188.pdf",
         "mcs2025-bauxite-alumina.pdf": "https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-bauxite-alumina.pdf",
         "phreeqc.dat": "https://raw.githubusercontent.com/usgs-coupled/phreeqc3/master/database/phreeqc.dat"}
HARTREE = 2625.49964                                    # kJ/mol
BOHR = 0.529177210903                                   # angstrom
CAL = 4.184                                             # J, the calorie of the source
FARADAY = 96485.33212                                   # C/mol
STEP = 8.314462618e-3 * 298.15 * math.log(10)           # kJ/mol for one power of ten in K at 25 degrees C
AL = 26.9815                                            # g/mol
CHARGE = {"Al+3": 3, "AlOH+2": 2, "Al(OH)2+": 1, "Al(OH)3": 0, "Al(OH)4-": -1}

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def heats():
    """Enthalpies of formation, kJ/mol."""
    return {r["species"]: float(r["dfH_kcal"]) * CAL for r in read("heats.csv") if r["dfH_kcal"]}


def gibbs():
    """Gibbs energies of formation, kJ/mol."""
    return {r["species"]: float(r["dfG_kcal"]) * CAL for r in read("heats.csv") if r["dfG_kcal"]}


def entropies():
    """Standard entropies, J/(K mol)."""
    return {r["species"]: float(r["S_cal"]) * CAL for r in read("heats.csv") if r["S_cal"]}


def prices():
    """[(year, dollars of that year for one pound)] in the United States."""
    return [(int(r["year"]), float(r["dollars_per_pound"])) for r in read("prices.csv")]


def mines():
    """[(country, mined in 2024, reserves or None)], in millions of tonnes."""
    return [(r["country"], float(r["mine_2024_kt"]) / 1000, float(r["reserves_kt"]) / 1000 if r["reserves_kt"] else None)
            for r in read("bauxite.csv")]


def walls():
    """log K1 and log K2 of the two walls over gibbsite, from the energies of the table of 1968."""
    g = gibbs()
    solid = g["Al2O3.3H2O(cr gibbsite)"] / 2
    acid = g["Al+3(aq)"] + 3 * g["H2O(liq)"] - solid
    base = g["Al(OH)4-(aq)"] - solid - g["H2O(liq)"]
    return -acid / STEP, -base / STEP


def lines(solid="gibbsite"):
    """The five species over a solid by the database of PHREEQC: {name: log c at pH 0}. The slope is minus the charge."""
    k = {r["name"]: float(r["log_k"]) for r in read("valley.csv")}
    return {name: k[solid] + (0 if name == "Al+3" else k[name]) for name in CHARGE}


def species(ph, solid="gibbsite"):
    """Concentrations of the five species at a pH, mol/L."""
    return {name: 10 ** (at0 - CHARGE[name] * ph) for name, at0 in lines(solid).items()}


def two(ph):
    """The two ions of the table of 1968 at a pH, mol/L."""
    k1, k2 = walls()
    return 10 ** (k1 - 3 * ph), 10 ** (k2 + ph)


def floor(total):
    """The pH where a total is least, to a thousandth, and the total there."""
    ph = min((x / 1000 for x in range(3000, 11000)), key=total)
    return ph, total(ph)


def places(name):
    """The atoms of a computed molecule: [(symbol, (x, y, z) in pm)]."""
    return [(r["atom"], (float(r["x_pm"]), float(r["y_pm"]), float(r["z_pm"]))) for r in read("computed-places.csv") if r["molecule"] == name]


def link(name, x, y):
    """The shortest distance of an atom x to an atom y in a computed molecule, pm."""
    atoms = places(name)
    return min(math.dist(p, q) for i, (a, p) in enumerate(atoms) for j, (b, q) in enumerate(atoms) if i != j and (a, b) == (x, y))


def energy(name):
    """The computed energy of a molecule with the larger basis, kJ/mol."""
    return next(float(r["E_large_hartree"]) for r in read("computed-energies.csv") if r["molecule"] == name) * HARTREE


def meetings():
    """Boron trifluoride with a giver, measured: [(giver, gas or crystal, B to N in pm, fold of the fluorines in degrees or None)]."""
    return [(r["giver"], r["state"], float(r["BN_pm"]), float(r["NBF_deg"]) - 90 if r["NBF_deg"] else None) for r in read("meetings.csv")]


def fold(bn):
    """How far the three fluorines are folded back when nitrogen is at a distance (pm), in degrees. The rule of Burns and others as Venter
    prints it: r = 158.0 - 44.1 log n, where n is nine times the square of the cosine of the angle N-B-F."""
    return math.degrees(math.asin(10 ** ((158.0 - bn) / 88.2) / 3))


def together(bn):
    """Boron trifluoride and ammonia at a distance, for drawings: [(symbol, (x, y, z) in pm)], boron at zero and nitrogen above it on z.
    The fold is that of the rule. The links to fluorine grow from their length in BF3 towards that in BF4- as the fold grows. Ammonia keeps its shape."""
    f = math.radians(fold(bn))
    r = link("BF3", "B", "F") + (link("BF4-", "B", "F") - link("BF3", "B", "F")) * 9 * math.sin(f) ** 2
    turns = [math.radians(t) for t in (0, 120, 240)]
    ammonia = places("NH3")
    down = -1 if ammonia[1][1][2] > 0 else 1
    return ([("B", (0, 0, 0))] + [("F", (r * math.cos(f) * math.cos(t), r * math.cos(f) * math.sin(t), -r * math.sin(f))) for t in turns]
            + [(s, (-x, -y, bn - down * z)) for s, (x, y, z) in ammonia])


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    h, g, s = heats(), gibbs(), entropies()
    ab = {"B-H": h["B(g)"] + 3 * h["H(g)"] - h["BH3(g)"], "B-F": h["B(g)"] + 3 * h["F(g)"] - h["BF3(g)"],
          "Al-F": h["Al(g)"] + 3 * h["F(g)"] - h["AlF3(g)"], "Al-Cl": h["Al(g)"] + 3 * h["Cl(g)"] - h["AlCl3(g)"]}
    out = {name: v / 3 for name, v in ab.items()}
    whole = 2 * h["B(g)"] + 6 * h["H(g)"] - h["B2H6(g)"]
    out["one bridge of diborane"] = (whole - 4 * out["B-H"]) / 2
    out["2 BH3 join"] = h["B2H6(g)"] - 2 * h["BH3(g)"]
    out["2 AlF3 join"] = h["Al2F6(g)"] - 2 * h["AlF3(g)"]
    out["2 AlCl3 join"] = h["Al2Cl6(g)"] - 2 * h["AlCl3(g)"]
    out["pKa of boric acid"] = (g["B(OH)4-(aq)"] - g["H3BO3(aq)"] - g["H2O(liq)"]) / STEP
    k1, k2 = walls()
    out["log K1"], out["log K2"] = k1, k2
    ph, least = floor(lambda x: sum(two(x)))
    out["floor of two, pH"], out["floor of two, nmol/L"] = ph, 1e9 * least
    ph, least = floor(lambda x: sum(species(x).values()))
    out["floor of five, pH"], out["floor of five, nmol/L"] = ph, 1e9 * least
    for x in (4, 5, 5.5, 6, 7, 7.5, 9):
        out[f"five at pH {x}, nmol/L"] = 1e9 * sum(species(x).values())
    out["fresh over gibbsite"] = 10 ** (lines("fresh")["Al+3"] - lines()["Al+3"])
    out["energy behind 8.11"] = g["Al2O3.3H2O(cr gibbsite)"] / 2 - 3 * g["H2O(liq)"] - lines()["Al+3"] * STEP
    oxide = g["Al2O3(cr corundum)"]
    out["cell with carbon"] = 3 * g["CO2(g)"] - 2 * oxide
    per_kg = 1000 / (4 * AL) / 3600
    out["least with carbon, kWh/kg"] = out["cell with carbon"] * per_kg
    out["least without carbon, kWh/kg"] = -2 * oxide * per_kg
    out["heat of a gram of Al"] = -h["Al2O3(cr corundum)"] / (2 * AL)
    out["heat of a gram of B"] = -h["B2O3(cr)"] / (2 * 10.81)
    out["heat of a gram of C"] = -h["CO2(g)"] / 12.011
    out["E of Al3+/Al"] = 1000 * g["Al+3(aq)"] / (3 * FARADAY)
    out["E in base"] = 1000 * (g["Al(OH)4-(aq)"] - 4 * g["OH-(aq)"]) / (3 * FARADAY)
    dh = h["AlF3(cr)"] / 3 - h["AlF(g)"]
    ds = s["AlF3(cr)"] / 3 + 2 * s["Al(cr)"] / 3 - s["AlF(g)"]
    out["AlF, H"], out["AlF, S"], out["AlF, T"] = dh, ds, 1000 * dh / ds
    out["fold at 167.3 pm"] = fold(167.3)
    price = dict(prices())
    out["price 1887 over 1897"] = price[1887] / price[1897]
    ore = {c: r / m for c, m, r in mines() if r}
    for c in ("Guinea", "Australia", "China", "Vietnam", "world"):
        out[f"years of ore, {c}"] = ore[c]
    return out


PRINTED = {"B-H": 372, "B-F": 646, "Al-F": 589.3, "Al-Cl": 424.9, "one bridge of diborane": 455, "2 BH3 join": -165,
           "2 AlF3 join": -218, "2 AlCl3 join": -124, "pKa of boric acid": 9.2, "log K1": 9.32, "log K2": -14.54,
           "floor of two, pH": 6.084, "floor of two, nmol/L": 5, "floor of five, pH": 6.3, "floor of five, nmol/L": 12,
           "five at pH 4, nmol/L": 1.4e5, "five at pH 5, nmol/L": 360, "five at pH 5.5, nmol/L": 52, "five at pH 6, nmol/L": 16,
           "five at pH 7, nmol/L": 28, "five at pH 7.5, nmol/L": 83, "five at pH 9, nmol/L": 2600, "fresh over gibbsite": 490,
           "energy behind 8.11": -478.5, "cell with carbon": 1981.7, "least with carbon, kWh/kg": 5.1,
           "least without carbon, kWh/kg": 8.1, "heat of a gram of Al": 31.05, "heat of a gram of B": 58.87,
           "heat of a gram of C": 32.8, "E of Al3+/Al": -1.68, "E in base": -2.31, "AlF, H": -243.2, "AlF, S": -173.9,
           "AlF, T": 1400, "fold at 167.3 pm": 15, "price 1887 over 1897": 20, "years of ore, Guinea": 57,
           "years of ore, Australia": 35,
           "years of ore, China": 7.3, "years of ore, Vietnam": 738, "years of ore, world": 64}


def agrees(value, printed):
    """True when the printed number is the value, rounded to the figures that are printed."""
    digits = len(f"{abs(printed):.10f}".rstrip("0").replace(".", "").strip("0"))
    unit = 10 ** (math.floor(math.log10(abs(printed))) - digits + 1)
    return abs(value - printed) <= 0.52 * unit


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:30} {value:12.4f}")
        if not agrees(value, PRINTED[name]):
            faults.append(name)
            print(f"fault: {name} is {value:.4f}, the chapter prints {PRINTED[name]}")
    print(f"{len(got)} numbers were computed again")


THREE = [math.radians(t) for t in (0, 120, 240)]


def tetrahedron(x, arm, p):
    r = p[0] / 3**0.5
    return [(x, (0, 0, 0))] + [(arm, (r * a, r * b, r * c)) for a, b, c in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]


def triangle(x, arm, p):
    return [(x, (0, 0, 0))] + [(arm, (p[0] * math.cos(a), p[0] * math.sin(a), 0)) for a in THREE]


def pyramid(x, arm, p):
    r, a = p[0], math.radians(p[1] * 50)
    return [(x, (0, 0, 0))] + [(arm, (r * math.sin(a) * math.cos(t), r * math.sin(a) * math.sin(t), -r * math.cos(a))) for t in THREE]


#        name, form, middle atom, neighbour, first guess, charge
JOBS = [("BF3", triangle, "B", "F", [1.31], 0), ("BF4-", tetrahedron, "B", "F", [1.41], -1),
        ("BH3", triangle, "B", "H", [1.19], 0), ("BH4-", tetrahedron, "B", "H", [1.24], -1),
        ("NH3", pyramid, "N", "H", [1.02, 1.35], 0)]


def least(atoms, start, charge, stop=2e-4):
    """The numbers for which the energy is least, the energy there, and the energy with the larger basis (hartree)."""
    import numpy as np
    from pyscf import dft, gto
    from scipy.optimize import minimize

    dm = [None]

    def run(x, basis="def2-svpd", slope=True):
        k = dft.RKS(gto.M(atom=atoms(x), basis=basis, charge=charge, unit="Angstrom", verbose=0), xc="b3lyp").density_fit()
        k.grids.level, k.conv_tol = 3, 1e-8
        e = k.kernel(dm0=dm[0] if slope else None)
        assert k.converged
        if not slope:
            return e
        dm[0] = k.make_rdm1()
        pull = k.nuc_grad_method()
        pull.grid_response = True
        pull = pull.kernel() / BOHR
        out = []
        for i in range(len(x)):
            h = np.zeros(len(x))
            h[i] = 1e-4
            step = np.array([v for _, v in atoms(x + h)], float) - np.array([v for _, v in atoms(x - h)], float)
            out.append((pull * step).sum() / 2e-4)
        return e, np.array(out)

    r = minimize(run, start, jac=True, method="BFGS", options={"gtol": stop, "maxiter": 25})
    return r.x, r.fun, run(r.x, "def2-tzvpd", False)


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def compute():
    """The two computed tables. Method: density functional B3LYP with density fitting, places with the basis def2-SVPD, one energy there with
    def2-TZVPD, the program PySCF 2.15.1. Each molecule keeps its symmetry. The atoms stand still in these energies."""
    rows, energies = [], []
    for name, form, x, arm, start, charge in JOBS:
        p, small, large = least(lambda y, form=form, x=x, arm=arm: form(x, arm, y), start, charge)
        rows += [[name, s, *(f"{100 * float(v):.2f}" for v in q)] for s, q in form(x, arm, p)]
        energies.append([name, charge, f"{small:.6f}", f"{large:.6f}"])
    write("computed-places.csv", ["molecule", "atom", "x_pm", "y_pm", "z_pm"], rows)
    write("computed-energies.csv", ["molecule", "charge", "E_small_hartree", "E_large_hartree"], energies)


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
        if got != want[name]:
            faults.append(name)
            print("fault:", name, "has another sum than on the first day")
        print(name, got)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--compute":
        compute()
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)

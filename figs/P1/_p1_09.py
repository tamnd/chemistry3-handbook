"""Shared by the figures of P1, Chapter 9: the colours, and the numbers of the bonds.

Bond lengths r_e in pm: Huber and Herzberg, constants of diatomic molecules, in the NIST Chemistry WebBook. Bond energies
D at 298.15 K in kJ/mol: from the enthalpies of formation in the CODATA key values (ATOMS and MOLECULES), so that each
number of the text has one source and is checked here. The curve of two hydrogen atoms and the density of the electrons
are calculated, see data/P1/pachucki-2010 and data/P1/h2-cloud.
"""

import csv
from pathlib import Path

import numpy as np
import yaml

from chb.figlib import elements as el
from chb.figlib import tint

PULL, PUSH = "#1D4ED8", "#B3471B"      # a force to the other atom, a force away from it
MARK = "#0F6868"                       # a line or a word that is not a thing
COPPER, SALT = "#B8693D", "#8FA3B0"
DATA = Path(__file__).resolve().parents[2] / "data" / "P1"

ATOMS = {"H": 217.998, "F": 79.38, "Cl": 121.301, "Br": 111.87, "I": 106.76, "N": 472.68, "O": 249.18}
MOLECULES = {"HH": 0, "FF": 0, "ClCl": 0, "BrBr": 30.91, "II": 62.42, "NN": 0, "OO": 0, "HF": -273.30, "HCl": -92.31,
             "HBr": -36.29, "HI": 26.50}
LENGTH = {"H2": 74.144, "F2": 141.193, "Cl2": 198.79, "Br2": 228.105, "I2": 266.63, "N2": 109.7685, "O2": 120.752,
          "HF": 91.6808, "HCl": 127.4552, "HBr": 141.4435, "HI": 160.916}


def energy(name):
    """The bond energy of a molecule of two atoms in kJ/mol, from the enthalpies of formation."""
    a, b = (name[:-1],) * 2 if name.endswith("2") else ("H", name[1:])
    return ATOMS[a] + ATOMS[b] - MOLECULES[a + b]


ENERGY = {name: energy(name) for name in LENGTH}
assert round(ENERGY["H2"], 1) == 436.0 and round(ENERGY["N2"], 1) == 945.4
assert round(ENERGY["F2"], 1) == 158.8 and round(ENERGY["Cl2"], 1) == 242.6


def table(folder, name):
    """The rows of data/P1/folder/extract/name.csv as numbers."""
    with open(DATA / folder / "extract" / f"{name}.csv", encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def spline(xs, ys):
    """The smooth curve through the points: cubic pieces, with no bend at the two ends."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    h, n = np.diff(x), len(x)
    a, r = np.eye(n), np.zeros(n)
    for i in range(1, n - 1):
        a[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    m = np.linalg.solve(a, r)

    def at(u):
        i = min(max(int(np.searchsorted(x, u)) - 1, 0), n - 2)
        p, q = (x[i + 1] - u) / h[i], (u - x[i]) / h[i]
        return float(p * y[i] + q * y[i + 1] + ((p ** 3 - p) * m[i] + (q ** 3 - q) * m[i + 1]) * h[i] ** 2 / 6)

    return at


_curve = table("pachucki-2010", "h2-curve")
energy_at = spline([r["d_pm"] for r in _curve], [r["E_kJ_per_mol"] for r in _curve])     # pm to kJ/mol, two H atoms
# The numbers of the text and of the answers.
assert [round(energy_at(d)) for d in (50, 74.14, 200)] == [-274, -458, -58]


def two_atoms(c, x, y, d, scale=0.012, force=0.0, r=53.0):
    """Two hydrogen atoms with their nuclei d pm apart and the middle at (x, y): clouds as pale discs of the radius r,
    nuclei as dots. force is the length of the arrows: more than 0 when they pull, less than 0 when they push."""
    half = scale * d / 2
    for s in (-1, 1):
        c.circle((x + s * half, y), scale * r, fill=tint(MARK, 0.8), color=MARK, width=0.6)
    for s in (-1, 1):
        c.circle((x + s * half, y), scale * r, color=MARK, width=0.6)
        c.point((x + s * half, y), r=1.9)
        if force:
            c.arrow((x + s * half, y), (x + s * (half - force), y), color=PULL if force > 0 else PUSH, width=1.6)


# ------------------------------------------------------------------------------- the account of the bonds, section 9.2
# All heats of formation of the flame are from NBS Technical Note 270, so that P1 and P2 (Chapter 3) keep one ledger.
_nbs = {k: v["dfH"] for k, v in yaml.safe_load((DATA.parents[1] / "thermo" / "nbs270.yaml").read_text(encoding="utf-8"))["species"].items()}
COST = {"4 C-H": _nbs["C(g)"] + 4 * _nbs["H(g)"] - _nbs["CH4(g)"], "2 O2": 4 * _nbs["O(g)"]}
PAY = {"CO2": _nbs["C(g)"] + 2 * _nbs["O(g)"] - _nbs["CO2(g)"],
       "2 H2O": 2 * (2 * _nbs["H(g)"] + _nbs["O(g)"] - _nbs["H2O(g)"])}
UP, DOWN = sum(COST.values()), sum(PAY.values())


def one(v):
    """A number with one decimal, a half rounded up."""
    return f"{v + 1e-6:.1f}"


assert [one(v) for v in (*COST.values(), *PAY.values())] == ["1663.4", "996.7", "1608.5", "1853.9"]
assert [one(v) for v in (UP, DOWN, DOWN - UP)] == ["2660.1", "3462.4", "802.3"]

# ------------------------------------------------------------------------------------------ the crystal of salt, section 9.3
EV = 96.485332                                         # kJ/mol for one electronvolt for each atom
IONIZE_NA, GIVE_CL = 5.13907696, 3.6127                # eV: NIST Atomic Spectra Database, NIST Chemistry WebBook
JUMP = (IONIZE_NA - GIVE_CL) * EV                      # kJ/mol, the price of the jump from Na to Cl
COULOMB = 138935.46                                    # kJ/mol pm: two unit charges at a distance in pm, from CODATA 2022
CELL = 564.02                                          # pm at 26 degrees: NBS Circular 539, volume II, page 43
NEAR = CELL / 2                                        # from an ion of the crystal to its neighbour
GAS_PAIR = 236.08                                      # pm, NaCl in the gas: NIST Chemistry WebBook
assert one(JUMP) == "147.3" and round(COULOMB / JUMP) == 943 and one(COULOMB / GAS_PAIR) == "588.5"


def shares(n):
    """Pulls less pushes on the ion in the middle of a cube with 2n + 1 ions on each edge, in units of one pull of the
    nearest neighbour. An ion on a face counts one half, on an edge one quarter, at a corner one eighth."""
    k = np.arange(-n, n + 1)
    x, y, z = np.meshgrid(k, k, k)
    r = np.sqrt(x ** 2 + y ** 2 + z ** 2)
    r[n, n, n] = np.inf
    part = np.where(abs(k) == n, 0.5, 1.0)
    weight = part[:, None, None] * part[None, :, None] * part[None, None, :]
    return float(np.sum(np.where((x + y + z) % 2, 1, -1) * weight / r))


def shells(reach):
    """The same sum over whole ions, ball by ball: (radius in units of the nearest distance, the sum so far)."""
    k = np.arange(-reach, reach + 1)
    x, y, z = np.meshgrid(k, k, k)
    r2, sign = (x ** 2 + y ** 2 + z ** 2).ravel(), np.where((x + y + z) % 2, 1, -1).ravel()
    out, total = [], 0.0
    for q in range(1, reach ** 2 + 1):
        here = sign[r2 == q].sum()
        if (r2 == q).any():
            total += here / q ** 0.5
            out.append((q ** 0.5, float(total)))
    return out


CUBES = {n: shares(n) for n in range(1, 11)}
assert [round(CUBES[n], 4) for n in (1, 2, 3, 4, 10)] == [1.4560, 1.7518, 1.7470, 1.7477, 1.7476]
assert round(1.7476 * COULOMB / NEAR) == 861
# From the elements to the crystal, kJ for one mole of NaCl. Atoms: CODATA key values. NaCl(cr): NBS Technical Note 270.
STEPS = {"free the Na": 107.5, "split the Cl2": ATOMS["Cl"], "ionize Na": IONIZE_NA * EV, "Cl takes it": -GIVE_CL * EV}
STEPS["the ions meet"] = _nbs["NaCl(cr)"] - sum(STEPS.values())
assert [one(abs(v)) for v in STEPS.values()] == ["107.5", "121.3", "495.8", "348.6", "787.2"]


# ------------------------------------------------------------------------------------------ the metal, section 9.4
CU_CELL = 361.50                                       # pm at 25 degrees: NBS Circular 539, volume I, page 15
CU_NEAR = CU_CELL / 2 ** 0.5                           # from a copper atom to each of its 12 neighbours
CU_APART = _nbs["Cu(g)"]                               # kJ/mol, copper metal to single atoms: NBS Technical Note 270
assert round(CU_NEAR) == 256 and one(CU_APART) == "338.3"

# ------------------------------------------------------------------------------ between the kinds of bond, section 9.5
# Electronegativity: S. S. Batsanov, Molecules 27, 8215 (2022), Table 1. Hydrogen is not in it. Where the table has two
# values, the metals have the one of their lower charge and the others the one with all outer electrons.
CHI = {"Li": 0.90, "Be": 1.45, "B": 1.90, "C": 2.37, "N": 2.85, "O": 3.32, "F": 3.78, "Na": 0.89, "Mg": 1.31, "Al": 1.64,
       "Si": 1.98, "P": 2.32, "S": 2.65, "Cl": 2.98, "K": 0.81, "Ca": 1.17, "Fe": 1.35, "Cu": 1.48, "Zn": 1.64, "Ga": 1.83,
       "Ge": 2.09, "As": 2.27, "Se": 2.61, "Br": 2.88, "I": 2.68, "Cs": 0.77, "Ba": 1.08, "Au": 1.78}
# Two borders from 358 compounds of known bond type: G. D. Sproul, ACS Omega 5, 11585 (2020), for the same kind of scale.
METAL_BELOW, IONS_BELOW = 2.10, 1.64


def region(a, b):
    """The corner of the triangle for the elements a and b: "metal" when both hold their electrons weakly, "ions" when
    one does, "shared" when none does."""
    low, high = sorted((CHI[a], CHI[b]))
    return "metal" if high < METAL_BELOW else "ions" if low < IONS_BELOW else "shared"


# A second scale, with hydrogen: C. Tantardini and A. R. Oganov, Nature Communications 12, 2087 (2021), Figure 1.
CHI_2 = {"H": 3.04, "Li": 2.17, "C": 3.15, "O": 3.78, "F": 4.00, "Na": 2.15, "Cl": 3.50, "K": 2.07, "Br": 3.45, "I": 3.20,
         "Cs": 1.97, "Ag": 2.88, "Tl": 2.26}
# Dipole moments in debye of molecules in the gas: NSRDS-NBS 10 (1967). Bond lengths in pm: NIST Chemistry WebBook.
DEBYE = 4.80320e-2                                     # one elementary charge moved by one picometre, in debye
DIPOLE = {"HF": 1.82, "HCl": 1.08, "HBr": 0.82, "HI": 0.44, "LiF": 6.33, "LiCl": 7.13, "LiBr": 7.27, "LiI": 7.43,
          "NaF": 8.16, "NaCl": 9.00, "KF": 8.60, "KCl": 10.27, "KBr": 10.41, "CsF": 7.88, "CsCl": 10.42, "AgCl": 5.73, "TlF": 4.23,
          "TlCl": 4.44, "CO": 0.112}
APART = {"HF": 91.6808, "HCl": 127.4552, "HBr": 141.4435, "HI": 160.916, "LiF": 156.3864, "LiCl": 202.0673,
         "LiBr": 217.0427, "LiI": 239.1924, "NaF": 192.5947, "NaCl": 236.0795, "KF": 217.1457, "KCl": 266.665,
         "KBr": 282.078, "CsF": 234.5351, "CsCl": 290.6272, "AgCl": 228.0792, "TlF": 208.4438, "TlCl": 248.4826,
         "CO": 112.8323}
SHARE = {k: 100 * DIPOLE[k] / (DEBYE * APART[k]) for k in DIPOLE}       # percent of one whole charge at the nuclei
assert [round(SHARE[k]) for k in ("HI", "HBr", "HCl", "HF", "NaCl", "LiF", "CO", "TlF", "AgCl")] == [6, 12, 18, 41, 79, 84, 2, 42, 52]


METAL, IONS, SHARED = COPPER, "#4C78A8", "#2E8B6F"     # the three corners of the triangle


def in_triangle(a, b):
    """The place of two elements: the mean of their electronegativities, and the difference."""
    return (CHI[a] + CHI[b]) / 2, abs(CHI[a] - CHI[b])


def triangle(c, words=True, high=1.0):
    """The triangle of bonding with its three regions. The canvas has the mean to the right and the difference up,
    stretched by high. Gives the map from (mean, difference) to the canvas."""
    lo, hi, m, i = CHI["Cs"], CHI["F"], METAL_BELOW, IONS_BELOW

    def at(low, top):
        return (low + top) / 2, high * (top - low)

    for corners, colour in (((at(lo, lo), at(m, m), at(lo, m)), METAL),
                            ((at(lo, m), at(i, m), at(i, hi), at(lo, hi)), IONS),
                            ((at(m, m), at(hi, hi), at(i, hi), at(i, m)), SHARED)):
        c.polygon(corners, fill=tint(colour, 0.82), color="none", width=0)
    c.path([at(lo, m), at(m, m)], color="muted", width=0.8, dash="dashed")
    c.path([at(i, m), at(i, hi)], color="muted", width=0.8, dash="dashed")
    c.polygon([at(lo, lo), at(hi, hi), at(lo, hi)], fill="none", width=1.0)
    for x in (1, 2, 3):
        c.segment((x, 0), (x, -0.05 * high), width=0.7)
        c.label((x, -0.05 * high), str(x), pos="below")
    c.segment((0.55, 0), (0.55, 3 * high), width=0.7)
    for y in (0, 1, 2, 3):
        c.segment((0.55, y * high), (0.5, y * high), width=0.7)
        c.label((0.5, y * high), str(y), pos="left")
    if words:
        c.text((lo + 0.08, -0.46 * high), "metallic", color=METAL)
        c.text((hi - 0.1, -0.46 * high), "covalent", color=SHARED)
        c.text(at(lo, hi), "ionic", color=IONS, pos="above", gap=7)
    return lambda mean, diff: (mean, high * diff)


def cation(c, x, y, r=0.34, show="symbol", size="footnotesize"):
    el.atom(c, (x, y), "Na", r=r, show=show, charge=1, size=size)


def anion(c, x, y, r=0.52, show="symbol", size="footnotesize"):
    el.atom(c, (x, y), "Cl", r=r, show=show, charge=-1, size=size)


def block(c, x, y, w, h=None, turn=0.35):
    """A block of salt with square corners that stands at (x, y), with its top and one side."""
    h = w if h is None else h
    dx, dy = turn * w, 0.25 * w
    c.polygon([(x, y + h), (x + w, y + h), (x + w + dx, y + h + dy), (x + dx, y + h + dy)], fill=tint(SALT, 0.88), width=0.7)
    c.polygon([(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)], fill=tint(SALT, 0.45), width=0.7)
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(SALT, 0.7), width=0.7)


__all__ = ["APART", "CELL", "CHI", "CHI_2", "COPPER", "COST", "COULOMB", "CUBES", "CU_APART", "CU_CELL", "CU_NEAR",
           "DIPOLE", "DOWN", "ENERGY", "GAS_PAIR", "GIVE_CL", "IONIZE_NA", "IONS", "IONS_BELOW", "JUMP", "LENGTH", "MARK",
           "METAL", "METAL_BELOW", "NEAR", "PAY", "PULL", "PUSH", "SALT", "SHARE", "SHARED", "STEPS", "UP", "anion", "block", "cation",
           "energy_at", "in_triangle", "one", "region", "shells", "table", "tint", "triangle", "two_atoms"]

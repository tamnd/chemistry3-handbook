"""The numbers of Chapters 5 and 6 of P8: the open isotherms, a straight line through points, and the laws of Langmuir and BET.

The page, the figures and the solutions take their numbers from here. Pressures are in bar, uptakes in mmol/g, areas in m²/g and heats in kJ/mol.
"""

import csv
import math
import os

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "P8")
GAS, AVOGADRO, KB = 8.314462618, 6.02214076e23, 1.380649e-23
ONE_N2 = 0.162                                    # nm² for one molecule of nitrogen, by agreement
STP = 22.414                                      # cm³ of gas at 0 °C and 1 atm in one mmol, times 1


def rows(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def butane(kelvin):
    a = sorted((float(r["pressure_bar"]), float(r["uptake_mmol_per_g"])) for r in rows("butane-on-carbon", "butane.csv") if r["temperature_K"] == f"{kelvin}.15")
    return np.array(a).T


def on_mof5(gas):
    return np.array([(float(r["pressure_bar"]), float(r["uptake_mmol_per_g"])) for r in rows("methane-on-mof5", "gases.csv") if r["gas"] == gas]).T


def nitrogen(solid, branch="ads"):
    """Relative pressure and uptake of nitrogen at 77 K on silica, nay, carbon or mcm41."""
    return np.array([(float(r["relative_pressure"]), float(r["uptake_mmol_per_g"])) for r in rows("nitrogen-on-" + solid, "nitrogen.csv") if r["branch"] == branch]).T


def lichrospher():
    return np.array([(float(r["relative_pressure"]), float(r["uptake_mmol_per_g"])) for r in rows("nitrogen-on-silica", "lichrospher.csv") if r["branch"] == "ads"]).T


def betsi(solid):
    """Relative pressure and uptake in mmol/g of one of the solids that 61 laboratories worked on."""
    a = np.array([(float(r["relative_pressure"]), float(r["uptake_cm3_stp_per_g"])) for r in rows("betsi-isotherms", "isotherms.csv") if r["solid"] == solid]).T
    return a[0], a[1] / STP


def areas():
    return rows("betsi-isotherms", "areas.csv")


# ------------------------------------------------------------------------------------------------------ a straight line
def line(x, y):
    """Slope, intercept and R² of the straight line with the smallest squares."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    slope = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    cut = y.mean() - slope * x.mean()
    return slope, cut, 1 - ((y - cut - slope * x) ** 2).sum() / ((y - y.mean()) ** 2).sum()


def between(x, y, a, b):
    keep = (x >= a - 1e-12) & (x <= b + 1e-12)
    return x[keep], y[keep]


# ------------------------------------------------------------------------------------------------------------ Langmuir
def theta(kp):
    return np.asarray(kp, float) / (1 + np.asarray(kp, float))


def langmuir(p, n, low=0.05, high=9e9):
    """The full layer, K and R² from the line p/n against p."""
    a, b = between(p, n, low, high)
    slope, cut, r2 = line(a, a / b)
    return 1 / slope, slope / cut, r2


def isostere(uptake):
    """The three pressures at which the carbon holds `uptake` of butane, by a straight line in the logarithm of the pressure between two points."""
    out = []
    for kelvin in (298, 323, 348):
        p, n = butane(kelvin)
        k = int(np.argmax(n >= uptake))
        s = (uptake - n[k - 1]) / (n[k] - n[k - 1])
        out.append(math.exp(math.log(p[k - 1]) + s * (math.log(p[k]) - math.log(p[k - 1]))))
    return out


def heat(uptake):
    """The heat of adsorption at one uptake from the three temperatures, in kJ/mol, and R² of the line."""
    slope, _, r2 = line([1 / 298.15, 1 / 323.15, 1 / 348.15], [math.log(p) for p in isostere(uptake)])
    return -slope * GAS / 1000, r2


# ----------------------------------------------------------------------------------------------------------------- BET
def bet(x, layer, c):
    """The uptake of the BET equation."""
    x = np.asarray(x, float)
    return layer * c * x / ((1 - x) * (1 + (c - 1) * x))


def window(x, n, a, b):
    """A dict with the slope, the intercept, the layer, C, the area, R² and the number of points of the BET line from a to b."""
    u, v = between(x, n, a, b)
    slope, cut, r2 = line(u, u / (v * (1 - u)))
    layer, c = 1 / (slope + cut), 1 + slope / cut
    return {"slope": slope, "cut": cut, "layer": layer, "c": c, "area": layer * AVOGADRO * 1e-3 * ONE_N2 * 1e-18, "r2": r2, "points": len(u)}


def allowed(x, n, a, b, near=0.2):
    """The four rules of the window: n(1 - x) grows, C is positive, the layer lies in the window, and its x is near 1/(1 + sqrt C)."""
    u, v = between(x, n, a, b)
    f = window(x, n, a, b)
    grows = bool((np.diff(v * (1 - u)) > 0).all())
    if f["c"] <= 0:
        return grows, False, False, False
    inside = bool(v[0] < f["layer"] < v[-1])
    k = int(np.argmax(n >= f["layer"]))
    read = float(x[k - 1] + (f["layer"] - n[k - 1]) / (n[k] - n[k - 1]) * (x[k] - x[k - 1])) if 0 < k else float("nan")
    want = 1 / (1 + math.sqrt(f["c"]))
    return grows, True, inside, bool(abs(read - want) <= near * want)

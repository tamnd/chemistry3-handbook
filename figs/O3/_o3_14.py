"""Numbers for the figures of Chapter 14 of O3: the measured rates, the lines of the cold spectra, the computed shapes, the years, and
the models of the chapter (two parabolas with a help, a line with an exchange). Everything with "MODEL" in its name is invented."""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R, KB_H = 8.314462618e-3, 2.083661912e10            # kJ/(mol K), and the Boltzmann constant over the Planck constant in 1/(s K)
ROOM = 298.15
MODEL_K = 100.0                                     # the energy of the crossing doubled, k a^2, in kJ/mol: the two parabolas of the chapter


def rows(*path):
    with open(os.path.join(HERE, "..", "..", "data", *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rates():
    """The measured constants in 1e-8 per second, and two that follow from the ratios of 1974."""
    k = {r["tosylate"]: float(r["k1_1e8_per_s"]) for r in rows("O3", "norbornyl-rates", "extract", "rates-1966.csv")}
    f = {r["equation"]: float(r["factor"]) for r in rows("O3", "norbornyl-rates", "extract", "factors-1974.csv")}
    k["exo-2-norbornyl"] = k["endo-2-norbornyl"] * f["6"]
    k["cyclohexyl"] = k["cyclopentyl"] / f["4"]
    return k


def factors():
    return {r["equation"]: float(r["factor"]) for r in rows("O3", "norbornyl-rates", "extract", "factors-1974.csv")}


def sticks():
    """The lines of the cold spectra: {temperature: [(ppm, atoms)]}."""
    out = {}
    for r in rows("O3", "norbornyl-lines", "extract", "lines.csv"):
        out.setdefault(int(r["temperature_celsius"]), []).append((float(r["shift_ppm"]), r["carbon_atoms"]))
    return out


def places(name):
    """The places of the atoms of a computed molecule in angstroms, turned so that C7 is up, the wing with C2 and C3 is to the right and the
    head C1 is nearer to the reader than C4. Where the computer had the other hand, this is the mirror image. Gives [(element, x, y, z)] with
    C1 at the index 0."""
    t = [r for r in rows("O3", "norbornyl-cation-computed", "extract", "places.csv") if r["molecule"] == name]
    p = np.array([[float(r[k]) for k in ("x_angstrom", "y_angstrom", "z_angstrom")] for r in t])
    middle = (p[0] + p[3]) / 2
    up = p[6] - middle
    side = (p[1] + p[2]) / 2 - (p[4] + p[5]) / 2 if name == "norbornane" else (p[2] - p[4])
    axis = p[0] - p[3]
    z = axis / np.linalg.norm(axis)
    y = up - (up @ z) * z
    y /= np.linalg.norm(y)
    x = np.cross(y, z)
    if x @ side < 0:                                 # keep a right-handed frame: turn it half round the line that goes up
        x, z = -x, -z
    q = (p - middle) @ np.array([x, y, z]).T
    q[:, 2] *= np.sign(q[0, 2])
    return [(r["element"], *v) for r, v in zip(t, q, strict=True)]


def facing(name, other=False):
    """The seven carbon atoms with the bond C1 to C2 at the bottom, C4 at the top, and C5 and C6 toward the reader, in angstroms. other gives
    the mirror image, in which C1 and C2 have changed their parts. Both are laid on the bridged ion as well as they fit."""
    def carbon(n):
        return np.array([a[1:] for a in places(n)][:7])

    def fit(p, q):
        a, b = p - p.mean(0), q - q.mean(0)
        u, _, v = np.linalg.svd(a.T @ b)
        s = np.sign(np.linalg.det(u @ v))
        return a @ (u @ np.diag([1, 1, s]) @ v)

    b = carbon("bridged")
    b = b - b.mean(0)
    x = b[1] - b[0]
    x /= np.linalg.norm(x)
    y = b[3] - (b[0] + b[1]) / 2
    y -= (y @ x) * x
    y /= np.linalg.norm(y)
    z = np.cross(x, y)
    if z @ b[5] < 0:
        z = -z
    turned = np.array([x, y, z]).T
    p = carbon(name)
    if other:
        p = p[[1, 0, 6, 3, 4, 5, 2]]
    if np.linalg.det([p[1] - p[0], p[3] - p[0], p[5] - p[0]]) * np.linalg.det([b[1] - b[0], b[3] - b[0], b[5] - b[0]]) < 0:
        p = p * [1, 1, -1]
    return fit(p, b) @ turned


def distances():
    return {r["molecule"]: {k: float(v) for k, v in r.items() if k != "molecule"} for r in rows("O3", "norbornyl-cation-computed", "extract", "distances.csv")}


def scan():
    """The distance C2 to C6 in pm and the energy in kJ/mol."""
    t = rows("O3", "norbornyl-cation-computed", "extract", "scan.csv")
    return [100 * float(r["distance_C2_C6_angstrom"]) for r in t], [float(r["energy_kJ_per_mol"]) for r in t]


def dates():
    return rows("O3", "norbornyl-dates", "extract", "dates.csv")


def climb(factor, kelvin=ROOM):
    """The difference of two heights that belongs to a factor of two rates, kJ/mol."""
    return R * kelvin * math.log(factor)


def melting(gap):
    """The exchange per second at which two lines with this gap in Hz melt."""
    return math.pi * gap / math.sqrt(2)


def limit(kelvin, gap=2500.0):
    """The largest pass that one line allows, kJ/mol."""
    return R * kelvin * np.log(KB_H * kelvin / melting(gap))


def often(kelvin, height):
    """How often per second a molecule climbs over a pass."""
    return KB_H * kelvin * math.exp(-height / (R * kelvin))


def line(f, gap, k, width=60.0):
    """The spectrum of two equal places at -gap/2 and +gap/2 with k exchanges per second each way; width is the width without exchange, Hz.
    The largest value of a lone sharp line is 1."""
    f = np.asarray(f, float)
    r2 = math.pi * width
    a = 1j * 2 * math.pi * (f - gap / 2) + r2 + k
    b = 1j * 2 * math.pi * (f + gap / 2) + r2 + k
    return ((a + b + 2 * k) / (a * b - k * k)).real * r2 / 2


def middle(x, help_):
    """MODEL. The lower energy of two parabolas with a help, over the place x of C6 (-1 at C1, +1 at C2), kJ/mol."""
    x = np.asarray(x, float)
    return MODEL_K / 2 * (x * x + 1) - np.sqrt((MODEL_K * x) ** 2 + help_ ** 2)


def pass_or_valley(help_):
    """MODEL. The height of the pass in the middle (positive), or how far the middle lies under the place of an ordinary form (negative)."""
    if help_ < MODEL_K:
        return MODEL_K / 2 * (1 - help_ / MODEL_K) ** 2
    return -float(middle(1.0, help_) - middle(0.0, help_))


HELPS = (60.0, 80.0, 100.0, 151.7)                  # MODEL. a pass of 8 and of 2, flat, and a valley of 20 kJ/mol
CAGE = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 6), (3, 6))

__all__ = ["CAGE", "HELPS", "KB_H", "R", "ROOM", "climb", "dates", "distances", "facing", "factors", "limit", "line", "melting", "middle", "often", "pass_or_valley", "places", "rates", "rows", "scan",
           "sticks"]

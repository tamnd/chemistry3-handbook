"""Shared by the figures of Q2, Chapter 10: the waves, strengths, motions and shieldings of data/Q2/spectra-5, the measured curves
of data/Q2/frozen-films, the measured bands and shifts of the text, the way from lines to a curve, and the axis of a spectrum.

All numbers of the chapter are computed here or in the figure, and an `assert` compares them with the text.
"""

from _q2_09 import (BACK, EXACT, FIELD, FILL, FULL, GRADIENT, GREY, HF, HYBRID, MARK, MEASURED, SMALL, WARN, arrow, bonds_of, card, computed,
                    graph, grid_table, line_fit, log, measured, models, molecule, np, page, pi, record, rect, rows, sqrt, table, through, tint, words)

from chb.figlib import physics as pl

HUE = {"HF": HF, "PBE": GRADIENT, "B3LYP": HYBRID}
MAIN = ("B3LYP", "6-31g*")
FACTOR = {("HF", "6-31g*"): 0.899, ("PBE", "6-31g*"): 0.986, MAIN: 0.960}            # CCCBDB, cccbdbscale2022

# measured, in the order of the computed waves, from the lowest to the highest
FORMALDEHYDE = (1167.0, 1249.0, 1500.0, 1746.0, 2782.5, 2843.0)                       # gas, shimanouchi1972
FORMALDEHYDE_STRENGTH = (6.5, 9.9, 11.2, 74.0, 75.5, 87.6)                            # km/mol, cccbdbmethanal2022
CARBON = {                                                                            # ppm in deuterochloroform, fulmer2010
    "ethanol": {"CH3": 18.41, "CH2": 58.28}, "acetone": {"CH3": 30.92, "CO": 207.07}, "acetic-acid": {"CH3": 20.81, "CO": 175.99},
    "methanol": {"CH3": 50.41}, "propene": {"CH3": 19.50, "CH2": 115.74, "CH": 133.91}, "ethane": {"CH3": 6.89},
    "propane": {"CH3": 16.63, "CH2": 16.37}}


# ---------------------------------------------------------------------------------------------- the tables
def films(name):
    """The measured curve of a frozen film: (wave in 1/cm, absorbance for one micrometre)."""
    return [(float(r["wavenumber_per_cm"]), float(r[name])) for r in rows("Q2/frozen-films/extract/films.csv")]


def _of(name, structure, method):
    return [r for r in rows(f"Q2/spectra-5/extract/{name}.csv") if (r["method"], r["set"], r["structure"]) == (*method, structure)]


def lines(structure, method=MAIN):
    """The computed lines: (wave in 1/cm, strength in km/mol), from the lowest to the highest wave."""
    out = [(float(r["wave_per_cm"]), float(r["strength_km_per_mol"])) for r in _of("waves", structure, method)]
    assert out == sorted(out) and out, structure
    return out


def atoms(structure, method=MAIN):
    """The computed places in angstroms."""
    return [(r["symbol"], tuple(float(r[k]) / 100 for k in ("x_pm", "y_pm", "z_pm"))) for r in _of("places", structure, method)]


def frame(structure, i, j, k, method=MAIN):
    """The turn that puts the way from atom i to atom j along x and atom k above it, in the plane of the page. The atoms count from 0."""
    p = [np.array(q) for _, q in atoms(structure, method)]
    x = p[j] - p[i]
    x = x / np.linalg.norm(x)
    y = p[k] - p[i]
    y = y - (y @ x) * x
    y = y / np.linalg.norm(y)
    return np.array([x, y, np.cross(x, y)])


def motion(structure, number, method=MAIN):
    """The arrows of a motion, one for each atom; the first motion has the number 1."""
    return np.array([[float(r[k]) for k in ("dx", "dy", "dz")] for r in _of("motions", structure, method) if int(r["number"]) == number])


def sigma(structure, method=MAIN):
    """The shieldings: (symbol, ppm) in the order of the atoms."""
    return [(r["symbol"], float(r["sigma_ppm"])) for r in _of("shieldings", structure, method)]


def place_names(structure):
    """A name for each atom: CO, CH, CH2, CH3 for carbon, OH and HC for hydrogen."""
    a = atoms(structure)
    near = [[] for _ in a]
    for i, j in bonds_of(a):
        near[i].append(j)
        near[j].append(i)
    out = []
    for i, (s, _) in enumerate(a):
        around = [a[j][0] for j in near[i]]
        if s == "C":
            h = around.count("H")
            out.append("CO" if h == 0 else "C" + "H" * (h > 0) + (str(h) if h > 1 else ""))
        elif s == "H":
            j = near[i][0]
            out.append("OH" if a[j][0] == "O" else "H of " + ("CH" + str([a[k][0] for k in near[j]].count("H"))).replace("CH1", "CH"))
        else:
            out.append(s)
    return out


def carbon(structure, method=MAIN):
    """The mean shielding of each kind of carbon atom."""
    names, got = place_names(structure), {}
    for n, (s, v) in zip(names, sigma(structure, method)):
        if s == "C":
            got.setdefault(n, []).append(v)
    return {n: sum(v) / len(v) for n, v in got.items()}


def tms(method=MAIN, symbol="C"):
    v = [x for s, x in sigma("tetramethylsilane", method) if s == symbol]
    return sum(v) / len(v)


# ---------------------------------------------------------------------------------------------- from lines to a curve
def curve(which, width, factor=1.0, grid=None):
    """The molar absorption in L/(mol cm), eq:irn-curve."""
    x = np.array(grid if grid is not None else [600 + 4 * i for i in range(726)], dtype=float)
    y = sum(100 / log(10) * 2 * s / (pi * width) / (1 + ((x - factor * w) / (width / 2)) ** 2) for w, s in which)
    return list(zip(x.tolist(), y.tolist()))


assert [round(max(y for _, y in curve([(1746, 74.0)], w, grid=[1746]))) for w in (20, 40)] == [102, 51]


def best_factor(measured_, computed_):
    """der:irn-best-factor, and the root of the mean square of what is left."""
    f = sum(a * b for a, b in zip(measured_, computed_)) / sum(b * b for b in computed_)
    return f, sqrt(sum((a - f * b) ** 2 for a, b in zip(measured_, computed_)) / len(measured_))


# ---------------------------------------------------------------------------------------------- the axis of a spectrum
class Strip:
    """A spectrum. The waves fall from left to right, as an instrument draws them."""

    def __init__(self, c, x0, x1, y0, high, left=3500.0, right=600.0, top=1.0, gap=None):
        self.c, self.x0, self.x1, self.y0, self.high, self.left, self.right, self.top = c, x0, x1, y0, high, left, right, top
        self.gap = gap                                                                 # (from, to): waves that are left out

    def x(self, wave):
        if self.gap:
            a, b = self.gap                                                            # a > b
            whole = (self.left - a) + (b - self.right) + 60
            s = self.left - wave if wave >= a else (self.left - a) + 60 + (b - wave)
            return self.x0 + (self.x1 - self.x0) * s / whole
        return self.x0 + (self.x1 - self.x0) * (self.left - wave) / (self.left - self.right)

    def y(self, v):
        return self.y0 + self.high * v / self.top

    def axis(self, ticks=(3500, 3000, 2500, 2000, 1500, 1000), name="wavenumber / cm$^{-1}$", labels=True, drop=0.85):
        self.c.segment((self.x0, self.y0), (self.x1, self.y0), width=0.9)
        for t in ticks:
            self.c.segment((self.x(t), self.y0), (self.x(t), self.y0 - 0.1), width=0.8)
            if labels:
                words(self.c, self.x(t), self.y0 - 0.36, str(t), size=SMALL)
        if name:
            words(self.c, (self.x0 + self.x1) / 2, self.y0 - drop, name)

    def draw(self, points, color=MEASURED, width=1.3, dash="solid"):
        part = []
        for w, v in sorted(points, reverse=True):
            if not self.right <= w <= self.left or (self.gap and self.gap[1] < w < self.gap[0]):
                if len(part) > 1:
                    self.c.path(part, color=color, width=width, dash=dash)
                part = []
                continue
            part.append((self.x(w), self.y(min(v, 1.02 * self.top))))
        if len(part) > 1:
            self.c.path(part, color=color, width=width, dash=dash)

    def sticks(self, which, color=HYBRID, factor=1.0, width=1.8, least=0.02):
        for w, s in which:
            if self.right <= factor * w <= self.left:
                self.c.segment((self.x(factor * w), self.y0), (self.x(factor * w), self.y(max(s, least * self.top))), color=color, width=width)


def arrows(c, structure, number, at, scale, turn, tilt, long=1.0, size=0.8, color=EXACT, method=MAIN, both=False, least=0.06, rotate=None):
    """A model with the arrows of one of its motions. Gives the point of each atom."""
    a = atoms(structure, method)
    if rotate is not None:
        a = [(s, tuple(float(v) for v in rotate @ np.array(p))) for s, p in a]
    d = motion(structure, number, method)
    d = d if rotate is None else d @ rotate.T
    mid = np.mean([p for _, p in a], axis=0)
    spots = molecule(c, a, at, scale=scale, turn=turn, tilt=tilt, size=size)
    for (_, p), v in zip(a, d):
        n = np.linalg.norm(v)
        if n < least:
            continue
        u = v / n
        ends = [models._place(np.array(p) - mid + t * u, turn, tilt, at, scale)[0] for t in ((-1, 1) if both else (1,)) for t in (t * long * n,)]
        for e in ends:
            s = models._place(np.array(p) - mid, turn, tilt, at, scale)[0]
            arrow(c, s, e, color=color, width=1.4, layer=MARK)
    return spots


__all__ = ["BACK", "CARBON", "EXACT", "FACTOR", "FIELD", "FILL", "FORMALDEHYDE", "FORMALDEHYDE_STRENGTH", "FULL", "GRADIENT", "GREY", "HF", "HUE",
           "HYBRID", "MAIN", "MARK", "MEASURED", "SMALL", "Strip", "WARN", "arrow", "arrows", "atoms", "best_factor", "bonds_of", "carbon", "card",
           "computed", "curve", "films", "frame", "graph", "grid_table", "line_fit", "lines", "log", "measured", "models", "molecule", "motion", "np", "page",
           "pi", "pl", "place_names", "record", "rect", "rows", "sigma", "sqrt", "table", "through", "tint", "tms", "words"]

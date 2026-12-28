"""Shared by the figures of Q2, Chapter 10: the waves, strengths, motions and shieldings of data/Q2/spectra-5, the waves
of data/Q2/waves-6-31gs that were computed by others, the measured curves of data/Q2/frozen-films, the measured bands and shifts of the text, the way from lines to a curve, and the axis of a spectrum.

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
    """Rows of our own run if there are some, and else rows of CCCBDB."""
    for folder in ("spectra-5", "waves-6-31gs"):
        if folder == "waves-6-31gs" and name not in ("waves", "places"):
            break
        got = [r for r in rows(f"Q2/{folder}/extract/{name}.csv") if (r["method"], r["set"].lower(), r["structure"]) == (*method, structure)]
        if got:
            return got
    return []


def triangle(c, p, color="ink", r=0.13):
    """Computed by others."""
    c.path([(p[0] + r * np.cos(pi * a / 180), p[1] + r * np.sin(pi * a / 180)) for a in (90, 210, 330)], closed=True, color=color, width=1.1,
           fill="white", layer=MARK)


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


def acetone_up():
    """The turn that puts the two CH3 carbon atoms of acetone side by side and the oxygen atom above them."""
    a = atoms("acetone")
    o = next(i for i, (s, _) in enumerate(a) if s == "O")
    far = sorted((np.linalg.norm(np.array(p) - np.array(a[o][1])), i) for i, (s, p) in enumerate(a) if s == "C")
    return frame("acetone", far[1][1], far[2][1], o)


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


def strongest(structure, low, high, method=MAIN):
    """The number of the strongest computed line between two waves; the first motion has the number 1."""
    which = [(s, i + 1) for i, (w, s) in enumerate(lines(structure, method)) if low <= w <= high]
    return max(which)[1]


def ethanol_lines():
    """One part of the anti shape and two parts of the gauche shape, as three stiff shapes of the same weight."""
    return [(w, s / 3) for w, s in lines("ethanol-anti")] + [(w, 2 * s / 3) for w, s in lines("ethanol-gauche")]


# ---------------------------------------------------------------------------------------------- shifts
def thirteen():
    """The carbon atoms with a measured shift: (molecule, kind, measured shift, computed shielding). Ethanol stands in its anti shape."""
    return [(m, k, v, carbon("ethanol-anti" if m == "ethanol" else m)[k]) for m, kinds in CARBON.items() for k, v in kinds.items()]


def shift_line(without=None):
    """The best line through the known molecules, eq:irn-line: (a, b) in delta = a - b sigma. One molecule can be left out."""
    slope, start = line_fit([(s, d) for m, _, d, s in thirteen() if m != without])
    return start, -slope


def rests(honest=False):
    """Measured minus line for the thirteen atoms. If honest, each molecule is forecast by the line through the others."""
    out = []
    for m, k, d, s in thirteen():
        a, b = shift_line(m if honest else None)
        out.append((m, k, d - (a - b * s)))
    return out


def spread(honest=True):
    r = [v for _, _, v in rests(honest)]
    return sqrt(sum(v * v for v in r) / len(r))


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


# ---------------------------------------------------------------------------------------------- three pictures that come back
def dist3(p, q):
    return float(np.linalg.norm(np.array(p) - np.array(q)))


def acetone_three(method=MAIN):
    """The places in the row of waves of the C=O stretch, the umbrella of the CH3 groups and the C-C-C stretch of acetone, from the motions of B3LYP."""
    return [strongest("acetone", low, high) - 1 for low, high in ((1700, 1900), (1370, 1440), (1220, 1300))]


def heap(c, y0, high, wide=None, names=False):
    """The misfits of the thirteen atoms as blocks over a scale, each block one step wide."""
    r = rests()
    top = max(abs(v) for _, _, v in r) if wide is None else wide
    step = 2 if wide is None else 5
    top = step * (int(top / step) + 1)
    f = pl.Frame(c, (-top, top), (0, 1), box=(1.0, y0, 13.0, y0 + 1))
    c.segment((1.0, y0), (13.0, y0), width=0.9)
    for t in range(-top, top + 1, step):
        c.segment((f(t, 0)[0], y0), (f(t, 0)[0], y0 - 0.1), width=0.8)
        words(c, f(t, 0)[0], y0 - 0.36, str(t).replace("-", "$-$"), size=SMALL)
    words(c, 7.0, y0 - 0.92, "measured minus line / ppm")
    seen = {}
    for m, k, v in sorted(r, key=lambda t: t[2]):
        i = int(np.floor(v))
        n = seen.get(i, 0)
        seen[i] = n + 1
        (xa, _), (xb, _) = f(i, 0), f(i + 1, 0)
        hue = GREY if wide is not None else HYBRID
        rect(c, xa, y0 + high * n, xb, y0 + high * (n + 1), color=hue, fill=hue, k=0.7)
        if names:
            words(c, (xa + xb) / 2, y0 + high * (n + 0.5), {"CO": "CO", "CH": "CH", "CH2": "CH$_2$", "CH3": "CH$_3$"}[k], size=SMALL)
    return f


def dots(c, where, left, name, hues, step):
    """Columns of misfits, one column for each way."""
    top = step * (int(max(abs(v) for r in left.values() for v in r) / step) + 1)
    f = pl.Frame(c, (0, len(left)), (-top, top), box=where)
    for t in range(-top, top + 1, step):
        c.segment(f(0, t), f(len(left), t), color=GREY, width=1.0 if t == 0 else 0.3)
        words(c, where[0] - 0.2, f(0, t)[1], str(t).replace("-", "$-$"), pos="left", size=SMALL)
    for i, (k, r) in enumerate(left.items()):
        for j, v in enumerate(r):
            computed(c, [f(i + 0.5 + min(0.09, 0.75 / len(r)) * (j - (len(r) - 1) / 2), v)], color=hues[k])
        words(c, f(i + 0.5, 0)[0], where[1] - 0.45, k, color=hues[k])
    words(c, where[0] - 0.9, where[3] + 0.45, name, pos="right", size=SMALL)
    return f


__all__ = ["BACK", "CARBON", "EXACT", "FACTOR", "FIELD", "FILL", "FORMALDEHYDE", "FORMALDEHYDE_STRENGTH", "FULL", "GRADIENT", "GREY", "HF",
           "HUE", "HYBRID", "MAIN", "MARK", "MEASURED", "SMALL", "Strip", "WARN", "acetone_three", "acetone_up", "arrow", "arrows", "atoms",
           "best_factor", "bonds_of", "carbon", "card", "computed", "curve", "dist3", "dots", "ethanol_lines", "films", "frame", "graph",
           "grid_table", "heap", "line_fit", "lines", "log", "measured", "models", "molecule", "motion", "np", "page", "pi", "pl",
           "place_names", "record", "rect", "rests", "rows", "shift_line", "sigma", "spread", "sqrt", "strongest", "table", "thirteen",
           "through", "tint", "tms", "triangle", "words"]

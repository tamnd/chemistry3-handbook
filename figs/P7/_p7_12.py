"""Shared by the figures of P7, Chapter 12: the borders of iron and zinc in a map of potential and pH, computed from the tables NBS 270, and
the invented lines of a rusting metal. Potentials in volts against SHE, current densities in microamperes for a square centimetre."""

import math
import os
import re

from _p7 import GREY, METAL, OXIDIZED, STRUT, WATER, tint
from _p7_01 import ROOT, rows
from _p7_05 import graph, powers, say
from _p7_06 import F, T, minus
from _p7_numbers import R, heat

from chb.figlib import BACK, MARK

S = math.log(10) * heat()                                  # V for a factor of ten or one unit of pH
YEAR = 365.25 * 86400                                      # s


def gibbs():
    """{species: kJ/mol}: the Gibbs energies of formation of thermo/nbs270.yaml, the tables NBS 270 at 1 bar, as the text uses them."""
    with open(os.path.join(ROOT, "thermo", "nbs270.yaml"), encoding="utf-8") as fh:
        found = re.findall(r"(?m)^  (\S+): \{.*?dfG: (-?[0-9.]+)", fh.read())
    return {name: float(v) for name, v in found}


ENERGY = gibbs()
assert [ENERGY[n] for n in ("Fe^2+(aq)", "Fe^3+(aq)", "Fe2O3(cr)", "Fe3O4(cr)", "Zn^2+(aq)", "ZnO(cr)")] == [-78.90, -4.7, -742.2, -1015.4, -147.06, -318.30]


# ------------------------------------------------------------------------------------------ the borders of iron
def borders(lg=-6):
    """The borders for 10^lg mol/L: numbers in V, and the pH of the upright line and of the two meeting points."""
    k = 1000 / F
    fe2, fe3, hem, mag, h2o = (ENERGY[n] for n in ("Fe^2+(aq)", "Fe^3+(aq)", "Fe2O3(cr)", "Fe3O4(cr)", "H2O(l)"))
    b = {
        "fe": k * fe2 / 2 + S / 2 * lg,                                        # Fe2+ and iron, level
        "ion": k * (fe3 - fe2),                                                # Fe3+ and Fe2+, level
        "mag2": -k * (3 * fe2 + 4 * h2o - mag) / 2 - 1.5 * S * lg,             # Fe3O4 and Fe2+, falls by 4 S
        "hem2": -k * (2 * fe2 + 3 * h2o - hem) / 2 - S * lg,                   # Fe2O3 and Fe2+, falls by 3 S
        "hemmag": -k * (2 * mag + h2o - 3 * hem) / 2,                          # Fe2O3 and Fe3O4, falls by S
        "magfe": -k * (4 * h2o - mag) / 8,                                     # Fe3O4 and iron, falls by S
    }
    b["up"] = -(1000 * (2 * fe3 + 3 * h2o - hem) / (math.log(10) * R * T) + 2 * lg) / 6     # pH, Fe2O3 and Fe3+
    b["p1"] = (b["magfe"] - b["fe"]) / S                                       # iron, Fe2+ and Fe3O4 meet
    b["p2"] = (b["hem2"] - b["hemmag"]) / S / 2                                # Fe2+, Fe3O4 and Fe2O3 meet
    b["e2"] = b["hemmag"] - S * b["p2"]
    return b


IRON = borders()
assert [round(IRON[k], 3) for k in ("fe", "ion", "mag2", "hem2", "hemmag", "magfe")] == [-0.586, 0.769, 1.412, 1.013, 0.214, -0.087]
assert [round(IRON[k], 2) for k in ("up", "p1", "p2")] == [1.37, 8.45, 6.75] and round(IRON["e2"], 3) == -0.185

O2 = -1000 * ENERGY["H2O(l)"] / 2 / F                                    # V, the upper line of water at pH 0
ZINC_LEVEL = 1000 * ENERGY["Zn^2+(aq)"] / 2 / F - 3 * S
ZINC_LEAN = 1000 * (ENERGY["ZnO(cr)"] - ENERGY["H2O(l)"]) / 2 / F
ZINC_UP = (ZINC_LEAN - ZINC_LEVEL) / S
assert [round(v, 3) for v in (O2, ZINC_LEVEL, ZINC_LEAN)] == [1.229, -0.940, -0.421] and round(ZINC_UP, 2) == 8.77

ION_FILL, METAL_FILL = tint(WATER, 0.94), tint(METAL, 0.72)
HEM_FILL, MAG_FILL = tint(OXIDIZED, 0.74), tint("#44403C", 0.6)


def segments(b, right=14, high=1.4):
    """The seven borders as pairs of points (pH, V), each cut where a third form takes over."""
    return {
        "fe": ((0, b["fe"]), (b["p1"], b["fe"])),
        "up": ((b["up"], b["ion"]), (b["up"], high)),
        "hem2": ((b["up"], b["hem2"] - 3 * S * b["up"]), (b["p2"], b["e2"])),
        "ion": ((0, b["ion"]), (b["up"], b["ion"])),
        "mag2": ((b["p2"], b["e2"]), (b["p1"], b["fe"])),
        "magfe": ((b["p1"], b["fe"]), (right, b["magfe"] - S * right)),
        "hemmag": ((b["p2"], b["e2"]), (right, b["hemmag"] - S * right)),
    }


def paper(c, box, y=(-1.0, 1.4), x=(0, 14), yt=(-1, -0.5, 0, 0.5, 1), xt=(0, 2, 4, 6, 8, 10, 12, 14), grid=False):
    """An empty sheet for a map: pH along the bottom, volts up the side."""
    return graph(c, x, y, box, xt, yt, "pH", "potential against SHE, V", yl=[minus(v, "g") for v in yt], grid=grid, down=0.72)


def field(c, f, points, fill):
    """A field of the map, given by its corners (pH, V)."""
    c.path([f(*p) for p in points], closed=True, color=None, fill=fill, layer=BACK)


def countries(c, f, b=IRON):
    """The five fields of iron as colours."""
    s, lo, hi = segments(b, f.xr[1], f.yr[1]), f.yr[0], f.yr[1]
    r = f.xr[1]
    field(c, f, [(0, lo), (0, b["fe"]), s["mag2"][1], s["magfe"][1], (r, lo)], METAL_FILL)
    field(c, f, [(0, b["fe"]), s["mag2"][1], s["mag2"][0], s["hem2"][0], (0, b["ion"])], ION_FILL)
    field(c, f, [(0, b["ion"]), s["ion"][1], s["up"][1], (0, hi)], ION_FILL)
    field(c, f, [s["mag2"][0], s["mag2"][1], s["magfe"][1], s["hemmag"][1]], MAG_FILL)
    field(c, f, [s["up"][1], s["up"][0], s["mag2"][0], s["hemmag"][1], (r, hi)], HEM_FILL)


def draw(c, f, b=IRON, names=None, **kw):
    """The borders themselves; names chooses some of them."""
    kw.setdefault("width", 1.5)
    for n, (p, q) in segments(b, f.xr[1], f.yr[1]).items():
        if names is None or n in names:
            c.segment(f(*p), f(*q), **kw)


def middle(c, f, b=IRON, width=1.5):
    """The part of the map around the wedge of magnetite, for a frame that ends at 0 V: fields and borders. Gives the two meeting points."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    p1, p2 = (b["p1"], b["fe"]), (b["p2"], b["e2"])
    m, h = (x1, b["magfe"] - x1 * S), (x1, b["hemmag"] - x1 * S)
    top = ((b["hem2"] - y1) / 3 / S, y1)
    edge = [top, (x0, y1)] if top[0] > x0 else [(x0, b["hem2"] - 3 * S * x0)]
    field(c, f, [(x0, y0), (x0, p1[1]), p1, m, (x1, y0)], METAL_FILL)
    field(c, f, [(x0, p1[1]), p1, p2, *edge], ION_FILL)
    field(c, f, [p2, p1, m, h], MAG_FILL)
    field(c, f, [edge[0], p2, h, (x1, y1), *([(x0, y1)] if len(edge) == 1 else [])], HEM_FILL)
    for p, q in (((x0, p1[1]), p1), (p1, m), (p1, p2), (p2, h), (edge[0], p2)):
        c.segment(f(*p), f(*q), width=width)
    return p1, p2


def water(c, f, colour=WATER, upper=O2):
    """The two lines of water, thin and dashed."""
    for e in (upper, 0):
        c.segment(f(f.xr[0], e - S * f.xr[0]), f(f.xr[1], e - S * f.xr[1]), color=colour, width=1.0, dash="dashed")


def form(c, p, words, **kw):
    """The name of a field in bold."""
    c.text(p, STRUT + r"\textbf{" + words + "}", **kw)


# ------------------------------------------------------------------------------------------ the invented lines
A1, B1, CEILING = -0.610, 0.118, 21.6                      # V, V, microamperes for a square centimetre
assert abs(4 * F * 2e-9 * 0.28 / 1e-3 * 100 - CEILING) < 0.05


def dissolve(e, shift=0.0):
    """The current density of the invented iron at e; shift is lg of a more eager metal."""
    return 10 ** ((e - A1) / B1 + shift)


def rest(j, shift=0.0):
    """The potential at which the invented iron gives j."""
    return A1 + B1 * (math.log10(j) - shift)


TAKER = "#86198F"                                          # the colour of the oxygen line, always dashed
A2 = 0.35                                                  # V, where the invented oxygen line has 1 microampere without a ceiling


def oxygen(e, ceiling=CEILING):
    """The size of the current that oxygen takes at e: a straight line that bends into the ceiling."""
    return 1 / (1 / ceiling + 10 ** ((e - A2) / B1))


assert round(rest(CEILING), 3) == -0.453 and abs(oxygen(-0.453) - CEILING) < 1e-3 and round(rest(CEILING / 2), 3) == -0.488


class Currents:
    """A graph of the size of a current, in powers of ten, against the potential. at(e, j) is a point; lines draws iron and oxygen."""

    def __init__(self, frame):
        self.f = frame

    def at(self, e, j):
        """The point for e in volts and j in microamperes for a square centimetre."""
        return self.f(e, math.log10(j))

    def curve(self, c, fun, e0, e1, **kw):
        """A curve j = fun(e), cut at the frame."""
        lo, hi = self.f.yr
        n = 400
        pts = [(e0 + (e1 - e0) * k / n, math.log10(fun(e0 + (e1 - e0) * k / n))) for k in range(n + 1)]
        c.path([self.f(e, v) for e, v in pts if lo - 1e-9 <= v <= hi + 1e-9], **kw)

    def lines(self, c, ceiling=CEILING, shift=0.0, left=-0.7, right=0.5, width=1.7):
        """Iron solid and oxygen dashed; gives the point where they cross."""
        self.curve(c, lambda e: dissolve(e, shift), left, right, color=OXIDIZED, width=width)
        self.curve(c, lambda e: oxygen(e, ceiling), left, right, color=TAKER, width=width, dash="dashed")
        return self.at(rest(ceiling, shift), ceiling)


E1, E3, FALL, FLAT = -0.4428, -0.28, 0.02, 0.1          # the invented metal with a nose at 10 and a skin at 0.1 microamperes


def nose(e):
    """The current density of the invented metal that gets a skin: up, down, and flat."""
    return 1 / (10 ** (-(e - E1) / B1) + 1 / (FLAT + 10 ** (-(e - E3) / FALL)))


assert abs(max(nose(-0.5 + k / 1000) for k in range(400)) - 10) < 0.02 and abs(nose(0.3) - FLAT) < 1e-4


def current(c, box, xr=(-0.7, 0.5), yr=(-1, 3), xt=(-0.6, -0.4, -0.2, 0, 0.2, 0.4), yt=(-1, 0, 1, 2, 3), names=True, up=0.28):
    """The empty sheet for the invented lines."""
    f = graph(c, xr, yr, box, xt, yt, "potential against SHE, V", "current density, µA/cm²" if names else "", xl=[minus(v, "g") for v in xt],
              yl=["0.1" if v == -1 else f"{10**v}" for v in yt], down=0.72, up=up)
    return Currents(f)


def thickness(j, mass=55.845, z=2, density=7.87, years=1.0):
    """Micrometres in a year from microamperes for a square centimetre."""
    return j * 1e-6 * mass / (z * F * density) * YEAR * years * 1e4


assert round(thickness(1), 1) == 11.6 and round(thickness(CEILING)) == 251 and round(thickness(1, 65.38, 2, 7.13), 1) == 15.0


def pipes():
    """{piece: (days, computed grams, weighed grams)} of the report."""
    return {r["specimen"]: (int(r["days"]), float(r["mass_calculated_g"]), float(r["mass_weighed_g"])) for r in rows("soil-1971", "pipes")}


SITES = {"F": "Berwick Lock", "E": "Bonnet Carre", "D": "Grenada Dam", "C": "Sardis Dam"}
LONG = {"F8": 168, "E8": 104, "D8": 65, "C8": 6.4}         # g, our sums over the readings of the report

__all__ = ["A1", "A2", "B1", "CEILING", "F", "GREY", "HEM_FILL", "ION_FILL", "IRON", "LONG", "MAG_FILL", "MARK", "METAL", "METAL_FILL", "O2", "OXIDIZED", "S", "SITES",
           "STRUT", "WATER", "ZINC_LEAN", "ZINC_LEVEL", "ZINC_UP", "TAKER", "Currents", "borders", "countries", "current", "dissolve", "draw", "field", "form", "graph", "middle", "minus", "nose", "oxygen", "paper", "pipes",
           "powers", "rest", "rows", "say", "segments", "thickness", "tint", "water"]

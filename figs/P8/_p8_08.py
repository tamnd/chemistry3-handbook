"""The numbers of P8, Chapter 8, and the axes, words and marks of its figures.

Each printed number of the chapter that a figure shows is computed here from the open tables or from the two laws of the chapter,
and an `assert` compares it with the text. Concentrations are in mmol/L, energies in kJ/mol, temperatures in degrees Celsius.
"""

import csv
import math
import os

from _p8 import ATTRACT, EDGE, GLASS, GRAIN, GREY, HEAD, METAL, OIL, OILEDGE, REPEL, SEAT, STRUT, TAIL, WATER, page, smooth
from _p8_ball import bend_of, chain, coat, cut, glass, head, oil_drop, polar, pool, random_ball, sign, soap, sodium, surface, tail

from chb.figlib import BACK, FILL, FULL, LABEL, MAIN, MARK, figure, tint

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")
CMC, BETA, N = 8.2, 0.69, 60                 # sodium dodecyl sulfate at 25 °C
RIGHT, WRONG = "#0F6868", "#BE123C"
FIRST = ("measured", "computed", "invented", "counted", "model", "drawn", "our")


def table(*path):
    with open(os.path.join(ROOT, *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------------ the numbers
TENSION = [(float(r["c_mmol_per_L"]), float(r["gamma_mN_per_m"])) for r in table("E1", "sds-cmc", "extract", "surface-tension.csv")]
CHAINS = {int(r["carbons"]): 1000 * float(r["cmc_mol_per_L"]) for r in table("E1", "sds-cmc", "extract", "cmc.csv")
          if r["head"] == "sulfate" and r["t_C"] == "40"}
HEAT = {float(r["t_C"]): 1000 * float(r["cmc_mol_per_L"]) for r in table("P8", "cmc-rows", "extract", "temperature.csv")}
SALT = [(1000 * float(r["salt_mol_per_L"]), 1000 * float(r["cmc_mol_per_L"]), r["method"]) for r in table("P8", "cmc-rows", "extract", "salt.csv")]
PLAIN = [(r["head"], int(r["carbons"]), 1000 * float(r["cmc_mol_per_L"])) for r in table("P8", "cmc-rows", "extract", "no-charge.csv")]


def fit(pts):
    """Slope and height at zero of the best straight line."""
    n = len(pts)
    mx, my = sum(x for x, _ in pts) / n, sum(y for _, y in pts) / n
    slope = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    return slope, my - slope * mx


LEFT = fit([(math.log10(x), y) for x, y in TENSION if 4.9 <= x <= 7.8])
FLAT = fit([(math.log10(x), y) for x, y in TENSION if 9 <= x <= 76])
KINK = 10 ** ((LEFT[1] - FLAT[1]) / (FLAT[0] - LEFT[0]))
assert (round(LEFT[1], 1), round(LEFT[0], 1), round(FLAT[1], 1), round(FLAT[0], 2)) == (75.9, -39.3, 42.5, -2.95)
assert round(KINK, 1) == 8.3 and len(TENSION) == 30


def solve(f, a, b):
    """The zero of f between a and b, by halving."""
    fa = f(a)
    for _ in range(100):
        m = (a + b) / 2
        if (f(m) > 0) == (fa > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


def free(total, n=N, c0=8.0):
    """Single molecules at a total, for a head without a charge and groups of n."""
    return solve(lambda x: x + c0 * (x / c0) ** n - total, 0.0, total)


def charged(total):
    """Single molecules of our guide, from the fixed product of soap and sodium with 31 percent of the sodium of the balls free."""
    if total <= CMC:
        return total
    return solve(lambda x: x * (x + (1 - BETA) * (total - x)) ** BETA - CMC ** (1 + BETA), 0.5, CMC)


def with_salt(salt):
    """The cmc of our guide with added salt."""
    return solve(lambda x: x * (x + salt) ** BETA - CMC ** (1 + BETA), 1e-4, CMC)


assert [round(free(t), 1) for t in (4, 7, 8, 9, 10, 16, 40)] == [4.0, 7.0, 7.6, 7.8, 7.8, 8.0, 8.2]
assert [round(charged(t), 1) for t in (16, 40)] == [7.2, 5.2]
assert abs(with_salt(100) - 1.446) < 0.002      # the first try of the page, without the small c, gives 1.46
B, A = fit([(k, math.log10(v / 1000)) for k, v in CHAINS.items()])
assert (round(A, 2), round(-B, 3)) == (1.54, 0.301) and round(1000 * 10 ** (A + 13 * B), 1) == 4.3
KJ = 8.314462618e-3


def gibbs(t):
    """The step into a ball at t °C with the smooth curve through the cmc: (G, H, -TS)."""
    xs, ys = list(HEAT), [math.log(v / 55345) for v in HEAT.values()]
    # a parabola through the values by least squares, in (t - 35) / 30
    m = [[sum(((x - 35) / 30) ** (i + j) for x in xs) for j in range(3)] for i in range(3)]
    v = [sum(y * ((x - 35) / 30) ** i for x, y in zip(xs, ys, strict=True)) for i in range(3)]
    for i in range(3):
        for j in range(i + 1, 3):
            k = m[j][i] / m[i][i]
            m[j] = [a - k * b for a, b in zip(m[j], m[i], strict=True)]
            v[j] -= k * v[i]
    k = [0.0] * 3
    for i in reversed(range(3)):
        k[i] = (v[i] - sum(m[i][j] * k[j] for j in range(i + 1, 3))) / m[i][i]
    u, kelvin = (t - 35) / 30, t + 273.15
    g = (1 + BETA) * KJ * kelvin * sum(k[i] * u ** i for i in range(3))
    h = -(1 + BETA) * KJ * kelvin ** 2 * sum(i * k[i] * u ** (i - 1) for i in (1, 2)) / 30
    return g, h, g - h


STEP = {t: gibbs(t) for t in (10, 25, 50)}
SHOWN = {10: (-35, 7, -42), 25: (-37, 0, -37), 50: (-40, -13, -27)}        # the table of the page, rounded so that each row adds up
assert all(abs(a - b) < 0.6 for t in SHOWN for a, b in zip(SHOWN[t], STEP[t], strict=True)) and all(g == h + o for g, h, o in SHOWN.values())


# ------------------------------------------------------------------------------------------------------ words, marks, axes
def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0].rstrip(",:") not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width, layer=MARK)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width, layer=MARK)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width, layer=MARK)


def dot(c, p, kind="measured", colour=EDGE, r=2.6):
    """A point of a graph: filled when it was measured, an open ring when it is invented."""
    if kind not in ("measured", "invented"):
        raise ValueError(f"{kind}: a point is measured or invented")
    c.point(p, color=colour, hollow=kind == "invented", r=r)


def mark(c, p, colour="ink", r=0.075):
    """A computed point of a curve: a small full square."""
    x, y = p
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=colour, color=colour, width=0.6, layer=MARK)


def rect(c, x0, y0, x1, y1, colour="ink", width=1.0, fill=None, layer=MAIN, dash="solid"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=width, fill=fill, layer=layer, dash=dash)


def panel(c, x0, y0, x1, y1, title=None, colour=GREY, share=0.94):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=colour, width=0.9, fill=tint(colour, share), layer=BACK)
    if title:
        words(c, (x0 + x1) / 2, y1 - 0.32, title)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, drop=0.78, logx=False, logy=False):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box
    fx, fy = (math.log10 if logx else float), (math.log10 if logy else float)

    def at(u, v):
        return x0 + (x1 - x0) * (fx(u) - fx(xs[0])) / (fx(xs[1]) - fx(xs[0])), y0 + (y1 - y0) * (fy(v) - fy(ys[0])) / (fy(ys[1]) - fy(ys[0]))

    for v in yticks:
        p = at(xs[0], v)
        if grid:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    for u in xticks:
        p = at(u, ys[0])
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - drop, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.25, y1 + 0.55, ylabel, pos="right", colour="mutedtext")
    return at


def curve(c, at, f, u0, u1, colour="ink", width=1.6, dash="solid", n=100, layer=MAIN, log=False):
    """The curve of f from u0 to u1."""
    us = [u0 * (u1 / u0) ** (i / n) if log else u0 + (u1 - u0) * i / n for i in range(n + 1)]
    c.path([at(u, f(u)) for u in us], color=colour, width=width, dash=dash, layer=layer)


def poly(c, at, pts, colour="ink", width=1.6, dash="solid", layer=MAIN):
    """A line through points that are given in numbers."""
    c.path([at(*p) for p in pts], color=colour, width=width, dash=dash, layer=layer)


def singles(c, places, charge=-1, length=0.55, r=0.1, ions=False, width=1.0):
    """Single molecules in water at the places (x, y, angle), each with its sodium beside it if ions is true."""
    for k, (x, y, a) in enumerate(places):
        soap(c, (x, y), a, charge, length, r, bend=bend_of(k, 50), swing=0.035, width=width)
        if ions:
            sodium(c, polar((x, y), a + 150, 0.34), 0.075)


__all__ = ["A", "ATTRACT", "B", "BACK", "BETA", "CHAINS", "CMC", "EDGE", "FILL", "FLAT", "FULL", "GLASS", "GRAIN", "GREY", "HEAD", "HEAT", "KINK", "KJ", "LABEL",
           "LEFT", "MAIN", "MARK", "METAL", "N", "OIL", "OILEDGE", "PLAIN", "REPEL", "RIGHT", "SALT", "SEAT", "SHOWN", "STEP", "STRUT", "TAIL", "TENSION", "WATER", "WRONG",
           "bend_of", "chain", "charged", "coat", "cross", "curve", "cut", "dot", "figure", "fit", "free", "gibbs", "glass", "head", "hook", "mark", "math",
           "oil_drop", "page", "panel", "plot", "polar", "poly", "pool", "random_ball", "rect", "says", "sign", "singles", "smooth", "soap", "sodium", "solve",
           "surface", "tail", "tint", "with_salt", "words"]

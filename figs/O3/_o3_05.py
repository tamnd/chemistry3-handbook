"""Shared by the figures of O3, Chapter 5: the numbers of the bend, of the brake and of the clock, graphs in centimetres, small people
and small molecules.

The bend, the runs, the salts and the counts of the lab are invented; the constants of the four cations come from `_o3_numbers`.
The numbers of the text are checked here with an `assert`.
"""

import math

import numpy as np
from _o3 import GREY, IN, OUT, POINT, POOR, PT, STRUT, model, page, tag, tint
from _o3_numbers import mayr

from chb.figlib import BACK as UNDER
from chb.figlib import physics as pl

lg = math.log10

# ------------------------------------------------------------------------------- the bend
K, TOP, STEP = 20.0, 2.0, 40.0                            # L/mol, 1/s, L/(mol s): the pair on the way, the dead end


def bend(b, top=TOP, k=K):
    """The constant of a run at the concentration b, with the ceiling top and the half point 1/k."""
    return top * k * b / (1 + k * b)


def share(b, k=K):
    return k * b / (1 + k * b)


def order(b, k=K):
    return 1 / (1 + k * b)


assert all(abs(bend(b) - STEP * b / (1 + K * b)) < 1e-12 for b in (0.01, 0.05, 0.3))
assert [round(12 * share(b)) for b in (0.010, 0.050, 0.25)] == [2, 6, 10]
assert [round(order(b), 1) for b in (0.0125, 0.033, 0.12)] == [0.8, 0.6, 0.3]

# ------------------------------------------------------------------------------- the first milliseconds, B at 0.050 mol/L
BIND, PART = 2000.0, 100.0                                # L/(mol s), 1/s
CATCH = BIND * 0.050 + PART                               # 1/s
SAME = bend(0.050)                                        # 1/s


def way(t):
    """Product as a share of A at the time t in seconds, with the pair on the way; little of A is used up."""
    return SAME * (t - (1 - math.exp(-CATCH * t)) / CATCH)


def dead_end(t):
    x = K * 0.050
    return SAME * t + SAME * x * (1 - math.exp(-CATCH * t)) / CATCH


assert CATCH == 200 and SAME == 1.0
assert [round(100 * f(0.020), 1) for f in (way, dead_end)] == [1.5, 2.5]

# ------------------------------------------------------------------------------- the brake
LIMIT = 1.0e10                                            # L/(mol s), the meeting of two partners, a round number
CATIONS = (("two dihydrobenzofuran", "two dihydrobenzofuran rings"), ("two p-methoxy", r"two \textit{p}-methoxy groups"),
           ("two p-methyl", r"two \textit{p}-methyl groups"), ("diphenylmethyl", "no group"))
ON = {key: mayr("80 % ethanol", key) for key, _ in CATIONS}                         # 1/s, with the solvent
HOME = {key: min(LIMIT, mayr("chloride", key)) for key, _ in CATIONS}               # L/(mol s), with chloride
HALF = {key: ON[key] / HOME[key] for key, _ in CATIONS}                             # mol/L
INKS = ("#0F6868", "#4C5FA8", "#8A6A2B", "#86198F")
DASH = ("solid", "dashed", "dash dot", "dotted")


def left(cl, half):
    return 1 / (1 + cl / half)


assert [float(f"{h:.1e}") for h in HALF.values()] == [0.0035, 0.0076, 0.061, 2.1]
assert [round(100 * left(0.050, h)) for h in HALF.values()] == [6, 13, 55, 98]


def own_brake(x, load):
    """k1 t until the part x is left, when load = a0 k-1/k2 and the chloride comes from the reaction itself."""
    return (1 + load) * math.log(1 / x) - load * (1 - x)


LOAD = 0.020 / HALF["two p-methoxy"]
assert [round(own_brake(x, LOAD), 1) for x in (0.5, 0.1)] == [1.2, 6.0]


# ------------------------------------------------------------------------------- graphs
def graph(c, box, xr, yr, x, y, xticks, yticks, xl=None, yl=None, grid=True, low=0.78, over=0.25, high=0.42):
    """A frame with the name of the x axis under its middle and the name of the y axis over its top. The names are words with math."""
    f = pl.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xticks, yticks=yticks, xticklabels=xl, yticklabels=yl, grid=grid, over=over)
    if x:
        c.text(((box[0] + box[2]) / 2, box[1] - low), STRUT + x)
    if y:
        c.text((box[0] - 0.1, box[3] + over + high - 0.2), STRUT + y, pos="right", gap=0)
    return f


def dots(c, f, xs, ys, colour=POINT, r=0.085, hollow=False):
    for x, y in zip(xs, ys, strict=True):
        c.circle(tuple(f(x, y)), r, fill="white" if hollow else colour, color=colour, width=0.9)


# ------------------------------------------------------------------------------- small molecules
A_INK, B_INK, PAIR = "#0F6868", IN, "#0F6868"


def a_ball(c, x, y, r=0.17, faded=False):
    c.circle((x, y), r, fill=tint(A_INK, 0.75) if faded else A_INK, color=A_INK, width=0.8)


def b_ball(c, x, y, r=0.17):
    c.circle((x, y), r, fill="white", color=B_INK, width=1.0)


def pair(c, x, y, r=0.17):
    a_ball(c, x - r, y, r)
    b_ball(c, x + r, y, r)


def product(c, x, y, r=0.17):
    """A and B in one piece: a capsule."""
    c.rounded_rect(x - 2 * r, y - r, x + 2 * r, y + r, r, color=A_INK, width=0.9, fill=tint(A_INK, 0.7))


def disc(c, x, y, words, ink=GREY, r=0.36, width=1.0):
    """An ion or a group as a disc with its letters."""
    c.circle((x, y), r, fill=tint(ink, 0.86), color=ink, width=width)
    if words:
        c.text((x, y), words, color=ink)


def cation(c, x, y, r=0.4):
    disc(c, x, y, r"$\mathrm{R}^{+}$", POOR, r)


def leaver(c, x, y, words=r"$\mathrm{Cl}^{-}$", ink=OUT, r=0.4):
    disc(c, x, y, words, ink, r)


def closed(c, x, y, words=r"$\mathrm{Cl}$", ink=OUT, r=0.4, core=r"$\mathrm{R}$", core_ink=GREY):
    """The compound R-X with the middle of its bond at (x, y)."""
    d = r + 0.12
    c.segment((x - d, y), (x + d, y), color="ink", width=1.6)
    disc(c, x - d, y, core, core_ink, r)
    disc(c, x + d, y, words, ink, r)


def spread(n, box, gap, seed=1, avoid=()):
    """n places in the box (x0, y0, x1, y1), each at least gap from the others and from those in avoid."""
    rng = np.random.default_rng(seed)
    out = [tuple(p) for p in avoid]
    first = len(out)
    for _ in range(200000):
        p = (rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3]))
        if all(math.dist(p, q) >= gap for q in out):
            out.append(p)
            if len(out) - first == n:
                return out[first:]
    raise ValueError("the places do not fit into the box")


# ------------------------------------------------------------------------------- people, seen from the front
def person(c, x, y, h=1.0, ink=GREY, fill=0.75):
    """A person with the feet at (x, y): a head and a body, and no face."""
    r = 0.17 * h
    w = 0.2 * h
    c.path([(x - w, y), (x - w, y + 0.42 * h), (x - 0.6 * w, y + 0.6 * h), (x + 0.6 * w, y + 0.6 * h), (x + w, y + 0.42 * h), (x + w, y)],
           closed=True, color=ink, width=0.9, fill=tint(ink, fill))
    c.circle((x, y + 0.79 * h), r, fill=tint(ink, fill), color=ink, width=0.9)


def three_laws(c, curves):
    """The three sets of runs of one problem; with curves only in the answer."""
    f = graph(c, (1.4, 1.3, 9.6, 4.6), (0, 0.10), (0, 4.4), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, in $10^{-3}\,\mathrm{s^{-1}}$",
              (0, 0.02, 0.04, 0.06, 0.08, 0.10), range(5), ["0", "0.02", "0.04", "0.06", "0.08", "0.10"])
    xs = (0.01, 0.02, 0.04, 0.06, 0.08, 0.10)
    sets = (("U", lambda b: 1.5, INKS[0], "solid", (0.03, -0.04, 0.02, -0.03, 0.04, -0.02), "level"),
            ("V", lambda b: bend(b, 4.0, 40), INKS[1], "dashed", (0.02, -0.03, 0.03, -0.02, -0.03, 0.03), "ceiling 4.0, half at 0.025"),
            ("W", lambda b: 30 * b, INKS[3], "dash dot", (-0.02, 0.03, -0.03, 0.02, 0.03, -0.03), "a line through zero"))
    for (name, law, ink, dash, off, words), y in zip(sets, (1.5, 3.35, 2.85), strict=True):
        if curves:
            f.curve(law, 0, 0.10, color=ink, width=1.3, dash=dash)
        dots(c, f, xs, [law(b) + d for b, d in zip(xs, off, strict=True)], ink, hollow=name == "V")
        c.text((9.85, f(0, y)[1]), STRUT + (f"{name}: {words}" if curves else f"set {name}"), pos="right", gap=0, color=ink, size="footnotesize" if curves else "normalsize")
    model(c, 13.3, 0.25)


__all__ = ["A_INK", "BIND", "B_INK", "CATCH", "CATIONS", "DASH", "HALF", "HOME", "INKS", "K", "LIMIT", "LOAD", "ON", "PART", "PT", "SAME",
           "STEP", "TOP", "UNDER", "a_ball", "b_ball", "bend", "cation", "closed", "dead_end", "disc", "dots", "graph", "leaver", "left", "lg",
           "math", "model", "np", "order", "own_brake", "page", "pair", "person", "pl", "product", "share", "spread", "tag", "three_laws", "way"]

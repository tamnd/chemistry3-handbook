"""Shared by the figures of A1, Chapter 5: the exact titration curve in both directions, the windows of the dyes, the colours of
the cabbage, and the flask, the burette and the crowd as small drawings. Lengths in centimetres (_a1.page)."""

import math
import random

from _a1 import ANALYTE, GREY, INDICATOR, MATRIX, PRODUCT, RIGHT, STRUT, TITRANT, WRONG, cross, hook, page, strip, tint
from _a1_numbers import PKA, mean_charge, shares

from chb.figlib import physics as phy

ETHANOIC, CITRIC, PHOSPHORIC = PKA["ethanoic acid"], PKA["citric acid"], PKA["phosphoric acid"]
CARBONIC, BORIC, AMMONIUM = PKA["carbon dioxide in water"], PKA["boric acid"], PKA["ammonium"]
STRONG = (-9.0,)                                       # a strong acid: every molecule has lost its proton
INK, SOFT = "#1F2937", "#CBD5E1"
WINDOWS = {"methyl orange": (3.4, 4.4), "methyl red": (4.2, 6.2), "bromothymol blue": (6.0, 7.6), "phenolphthalein": (8.2, 9.8)}


def surplus(pH):
    """Delta = [H3O+] - [OH-] in mol/L."""
    return 10 ** -pH - 10 ** (pH - 14)


def volume(pH, acids, v0=25.0, cb=0.1, sodium=0.0):
    """The mL of strong base for a pH: eq:abt-volume. acids are pairs (constants, mol/L); sodium is a base that is there before."""
    charge = sum(c * mean_charge(k, pH) for k, c in acids) - sodium
    return v0 * (charge - surplus(pH)) / (cb + surplus(pH))


def acid_volume(pH, acids, sodium, v0=25.0, ca=0.1):
    """The mL of strong acid for a pH, when the flask has the acids and as much sodium as given."""
    charge = sodium - sum(c * mean_charge(k, pH) for k, c in acids)
    return v0 * (charge + surplus(pH)) / (ca - surplus(pH))


def solve(f, v, lo=0.0, hi=14.0, falls=False):
    """The pH where f(pH) = v, by halving."""
    for _ in range(70):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) < v) != falls else (lo, m)
    return (lo + hi) / 2


def ph_at(v, acids, v0=25.0, cb=0.1, sodium=0.0):
    """The pH after v mL of base."""
    top = 14 + math.log10(cb) - 1e-9
    return solve(lambda p: volume(p, acids, v0, cb, sodium), v, -1.0, top)


def ph_acid(v, acids, sodium, v0=25.0, ca=0.1):
    """The pH after v mL of strong acid."""
    return solve(lambda p: acid_volume(p, acids, sodium, v0, ca), v, -math.log10(ca) + 1e-9, 14.0, falls=True)


def way(f, v0, v1, n=900):
    """The points (volume, pH) of a curve given as pH -> volume, between two volumes."""
    pts = [(f(p), p) for p in (14.5 * i / n for i in range(n + 1))]
    return [(v, p) for v, p in pts if v0 <= v <= v1 and abs(v) < 1e4]


FLASK = [(ETHANOIC, 0.1)]                              # ethanoic acid, 25.00 mL with 0.100 mol/L, and base with 0.100 mol/L
assert [f"{ph_at(v, FLASK):.2f}" for v in (0, 12.5, 24.9, 25, 25.1)] == ["2.88", "4.76", "7.15", "8.73", "10.30"]
assert [f"{volume(p, FLASK):.2f}" for p in (4, 5, 6, 8.2, 10)] == ["3.69", "15.90", "23.65", "24.99", "25.05"]

def lemon(share, gas, acid_mol=0.50 / 192.12, start=0.100, per_litre=5 / 286.14 / 0.105):
    """The pH in a cup with citric acid when a share of the washing soda for all three protons is in and the water holds the
    concentration gas of carbon dioxide."""
    carbonate = 1.5 * share * acid_mol
    vol = start + carbonate / per_litre

    def rest(p):
        one = gas * 10 ** (p - CARBONIC[0])
        return acid_mol / vol * mean_charge(CITRIC, p) + one + 2 * one * 10 ** (p - CARBONIC[1]) - surplus(p)
    return solve(rest, 2 * carbonate / vol)


assert [f"{lemon(0.9, g):.2f}" for g in (0, 1e-4, 1e-3, 3e-3)] == ["6.77", "6.75", "6.61", "6.46"]
assert [f"{lemon(1.1, g):.2f}" for g in (0, 1e-4, 1e-3, 3e-3)] == ["11.79", "8.16", "7.28", "6.92"]

# The colours of cabbage juice by the pH, near those of the photograph in S13; the shades are ours, as in P2
_JUICE = ((1.0, "#C4203A"), (3.0, "#D0305E"), (4.5, "#C04C86"), (5.5, "#9A4C97"), (6.5, "#6E4FA3"), (7.3, "#3C62A8"),
          (8.5, "#2F6F8F"), (9.5, "#2F7F62"), (11.0, "#4F9560"), (12.5, "#D9BF3C"), (14.0, "#D9BF3C"))


def cabbage(pH):
    """The colour of the juice at a pH, between the shades of the table."""
    for (a, x), (b, y) in zip(_JUICE, _JUICE[1:], strict=False):
        if pH <= b:
            t = max(0.0, (pH - a) / (b - a))
            return "#" + "".join(f"{round((1 - t) * int(x[i:i + 2], 16) + t * int(y[i:i + 2], 16)):02X}" for i in (1, 3, 5))
    return _JUICE[-1][1]


def graph(c, xr, yr, box, xt, yt, x="volume of base in mL", y="pH", grid=True, below=0.72, xl=None, yl=None):
    """A frame with the name of the x axis under it and the name of the y axis over it."""
    f = phy.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, grid=grid, over=0.2, xticklabels=xl, yticklabels=yl)
    if x:
        c.text(((box[0] + box[2]) / 2, box[1] - below), STRUT + x, color="mutedtext")
    if y:
        c.text((box[0] - 0.35, box[3] + 0.42), STRUT + y, pos="right", color="mutedtext", gap=0)
    return f


def draw(c, f, pts, color=ANALYTE, width=2.2, dash="solid"):
    """A curve through data points (x, y) in the frame f."""
    c.path([f(x, y) for x, y in pts], color=color, width=width, dash=dash)


def height(pk, c_full):
    """The height of the cliff within 0.1 % on both sides, for a weak acid with the concentration c_full in the full flask."""
    a = [((pk,), 2 * c_full)]
    return ph_at(25.025, a, cb=2 * c_full) - ph_at(24.975, a, cb=2 * c_full)


assert [f"{height(k, 0.05):.2f}" for k in (3, 5, 7, 9, 11)] == ["3.69", "1.72", "0.30", "0.03", "0.00"] and f"{height(4.757, 0.05):.2f}" == "1.95"


def border(h, pk):
    """The log of the concentration in the full flask at which the cliff has the height h."""
    return solve(lambda y: height(pk, 10 ** y), h, -6.0, 1.0)


def will_map(c, box):
    """The map of the constant (to the right) and the concentration (upwards), with the lines for heights of 2 and of 0.4."""
    f = graph(c, (0, 12), (-4, 0), box, range(0, 13, 2), range(-4, 1), x=r"$\mathrm{p}K_\mathrm{a}$ of the acid", y="concentration in the full flask, in mol/L",
              yl=["0.0001", "0.001", "0.01", "0.1", "1"], grid=False)
    two, low = ([(k / 4, border(h, k / 4)) for k in range(49)] for h in (2.0, 0.4))
    c.region([f(0, 0), f(0, two[0][1]), *(f(*q) for q in two if q[1] <= 0), f(next(k for k, y in two if y > 0) - 0.12, 0)], color=PRODUCT, k=0.86)
    grey = [q for q in low if q[1] <= 0]
    edge = f(8.0 + (0 - border(0.4, 8.0)), 0)
    c.region([f(0, -4), *(f(k, max(y, -4)) for k, y in grey), edge, f(12, 0), f(12, -4)], color=GREY, k=0.8)
    c.segment(f(0, -4), f(0, 0), width=1.0)
    c.segment(f(0, -4), f(12, -4), width=1.0)
    draw(c, f, [q for q in two if q[1] <= 0] + [(5 + (0 - border(2.0, 5)), 0)], PRODUCT, 1.8)
    c.path([f(k, max(y, -4)) for k, y in grey] + [edge], color=GREY, width=1.8)
    return f


def dot(c, p, color=ANALYTE, r=0.1, hollow=False):
    c.circle(p, r, n=24, fill="white" if hollow else color, color=color if hollow else "white", width=1.2 if hollow else 0.6)


def flask(c, x, y, h, colour=None, full=0.42):
    """A conical flask with the middle of its floor at (x, y) and the height h."""
    w, n = 0.42 * h, 0.13 * h
    top = 0.72 * h

    def side(z):
        return w + (n - w) * z / top
    if colour:
        z = full * h
        c.polygon([(x - side(0.03 * h), y + 0.03 * h), (x + side(0.03 * h), y + 0.03 * h), (x + side(z), y + z), (x - side(z), y + z)],
                  fill=colour, color=None)
    c.path([(x - 1.35 * n, y + h), (x - n, y + 0.97 * h), (x - n, y + top), (x - w, y + 0.05 * h), (x - 0.95 * w, y), (x + 0.95 * w, y),
            (x + w, y + 0.05 * h), (x + n, y + top), (x + n, y + 0.97 * h), (x + 1.35 * n, y + h)], color="#5B6472", width=1.1)


def burette(c, x, y, h, full=0.7, colour="#DCE6EE", r=0.17):
    """A burette with its tip at (x, y) and the height h; the part full holds liquid."""
    c.polygon([(x - r, y + 0.28 * h), (x + r, y + 0.28 * h), (x + r, y + (0.28 + 0.7 * full) * h), (x - r, y + (0.28 + 0.7 * full) * h)],
              fill=colour, color=None)
    c.path([(x - r, y + h), (x - r, y + 0.27 * h), (x - 0.05, y + 0.2 * h), (x - 0.05, y), (x + 0.05, y), (x + 0.05, y + 0.2 * h),
            (x + r, y + 0.27 * h), (x + r, y + h)], color="#5B6472", width=1.0)
    for k in range(9):
        z = y + (0.33 + 0.075 * k) * h
        c.segment((x - r, z), (x - r + (0.17 if k % 2 else 0.24), z), color="#5B6472", width=0.6)
    c.segment((x - 0.2, y + 0.15 * h), (x + 0.24, y + 0.15 * h), color="#5B6472", width=2.4)


def drop(c, x, y, r=0.1, colour="#8FB3CC"):
    """A falling drop with its middle at (x, y)."""
    c.polygon([(x, y + 2.1 * r), *((x + r * math.cos(t), y + r * math.sin(t)) for t in (math.radians(30 - 24 * i) for i in range(11)))],
              fill=colour, color="#5B6472", width=0.6)


def places(n, box, r, seed=1, tries=60000):
    """n places in a box (x0, y0, x1, y1), each at least 2.15 r from the others, with a fixed seed."""
    rng, got = random.Random(seed), []
    for _ in range(tries):
        if len(got) == n:
            return got
        p = rng.uniform(box[0] + r, box[2] - r), rng.uniform(box[1] + r, box[3] - r)
        if all(math.dist(p, q) > 2.15 * r for q in got):
            got.append(p)
    raise ValueError("the box is too small for the crowd")


def grid_places(n, box, seed=1, shake=0.12):
    """n places on a shaken grid that fills the box, in a random order."""
    w, h = box[2] - box[0], box[3] - box[1]
    cols = max(1, round(math.sqrt(n * w / h)))
    rows = math.ceil(n / cols)
    rng = random.Random(seed)
    got = [(box[0] + w * (i % cols + 0.5 + rng.uniform(-shake, shake)) / cols, box[1] + h * (i // cols + 0.5 + rng.uniform(-shake, shake)) / rows)
           for i in range(n)]
    rng.shuffle(got)
    return got


def acid(c, p, r=0.1, colour=ANALYTE):
    """A molecule that still has its proton: a full circle."""
    c.circle(p, r, n=20, fill=colour, color=colour, width=0.7)


def ion(c, p, r=0.1, colour=ANALYTE):
    """The ion without the proton: an open circle."""
    c.circle(p, r, n=20, fill="white", color=colour, width=1.0)


def hydroxide(c, p, r=0.06, colour=INK):
    c.circle(p, r, n=16, fill=colour, color=colour, width=0.5)


__all__ = ["AMMONIUM", "ANALYTE", "BORIC", "CARBONIC", "CITRIC", "ETHANOIC", "FLASK", "GREY", "INDICATOR", "INK", "MATRIX", "PHOSPHORIC", "PRODUCT",
           "RIGHT", "SOFT", "STRONG", "STRUT", "TITRANT", "WINDOWS", "WRONG", "acid", "acid_volume", "burette", "cabbage", "cross", "dot", "draw",
           "drop", "flask", "graph", "grid_places", "height", "hook", "hydroxide", "ion", "lemon", "mean_charge", "page", "ph_acid", "ph_at", "places", "shares",
           "solve", "strip", "surplus", "tint", "volume", "way", "will_map"]

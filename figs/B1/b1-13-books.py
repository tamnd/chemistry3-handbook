"""B1, Chapter 13, Sections 1 and 2: the soup after each sieve, the light at 280 nm, the dye with its line, and four books of a purification."""

import math

import numpy as np
from _b1 import DNA, PROTEIN, page, tint
from _b1_13 import BLUE, BOOKS, GREY, STEPS, UNITS, bar, books, lines, words
from chb.figlib import FULL, figure

COLOURS = "real"
W = FULL * 2.54
# lysozyme, L/(g cm), from the measured curves of its 6 tryptophans and 3 tyrosines
CURVE = {240: 0.80, 250: 1.03, 260: 1.78, 270: 2.48, 275: 2.58, 280: 2.54, 290: 1.41, 300: 0.19, 310: 0.03}


def smooth(xs, ys, n=160):
    """A curve through points without a bump between them (Fritsch and Carlson)."""
    xs, ys = np.array(xs, float), np.array(ys, float)
    h, d = np.diff(xs), np.diff(ys) / np.diff(xs)
    m = np.zeros(len(xs))
    for i in range(1, len(xs) - 1):
        if d[i - 1] * d[i] > 0:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    m[0], m[-1] = d[0], d[-1]
    out = []
    for x in np.linspace(xs[0], xs[-1], n):
        i = min(np.searchsorted(xs, x, "right") - 1, len(h) - 1)
        t = (x - xs[i]) / h[i]
        out.append((x, (1 + 2 * t) * (1 - t) ** 2 * ys[i] + t * (1 - t) ** 2 * h[i] * m[i] + t * t * (3 - 2 * t) * ys[i + 1] + t * t * (t - 1) * h[i] * m[i + 1]))
    return out


def frame(c, x0, y0, w, h, xs, ys, tx, ty, xlabel, ylabel):
    """Two axes for a graph with its own scales. Gives the map of the graph."""
    def g(x, y):
        return (x0 + w * (x - xs[0]) / (xs[1] - xs[0]), y0 + h * (y - ys[0]) / (ys[1] - ys[0]))
    c.segment((x0, y0), (x0 + w, y0), color="ink", width=1.0)
    c.segment((x0, y0), (x0, y0 + h), color="ink", width=1.0)
    for t in tx:
        c.segment(g(t, ys[0]), (g(t, ys[0])[0], y0 - 0.1), color="ink", width=0.8)
        c.text((g(t, ys[0])[0], y0 - 0.08), f"{t:g}", pos="below", gap=3)
    for t in ty:
        c.segment(g(xs[0], t), (x0 - 0.1, g(xs[0], t)[1]), color="ink", width=0.8)
        c.text((x0 - 0.08, g(xs[0], t)[1]), f"{t:g}", pos="left", gap=3)
    words(c, (x0 + w / 2, y0 - 0.95), xlabel, pos="center", gap=0)
    words(c, (x0 - 0.7, y0 + h + 0.4), ylabel, gap=0)
    return g


@figure("b1-13-soup-after-each-sieve", size=(FULL, 2.75), kind="graph",
        alt="Five upright bars of equal height, each with the shares of the six proteins. In the soup T is 0.6 percent, after the sieve for charge 1.6, after "
            "oil 3.1, after the partner 59 and after size 90 percent. E, B and C fill most of the first bar, A most of the second and third, and D the rest of "
            "the last. Above the bars stands the amount: 5000, 1657, 742, 34.8 and 20.0 milligrams.")
def shares(c):
    page(c, FULL, 2.75)
    names = ("the soup", "1 charge", "2 oil", "3 partner", "4 size")
    grey = {"E": 0.35, "B": 0.5, "C": 0.65, "A": 0.78, "D": 0.9}
    y0, high, w = 0.75, 4.95, 1.35
    for k, s in enumerate(STEPS):
        x, y, all_ = 1.9 + 2.35 * k, y0, sum(s.values())
        for p in ("T", "D", "A", "C", "B", "E"):
            h = high * s[p] / all_
            if h > 0.02:
                bar(c, x, y, w, h, PROTEIN if p == "T" else GREY, tint(PROTEIN, 0.45) if p == "T" else tint(GREY, grey[p]), 0.6)
            if h > 0.36:
                words(c, (x + w / 2, y + h / 2), p, "ink", "center", 0)
            y += h
        t = 100 * s["T"] / all_
        words(c, (x + w, y0 + min(high * t / 200, 2.2) + (0.12 if t < 5 else 0)), f"{t:.1f} \\%" if t < 5 else f"{t:.0f} \\%", PROTEIN, gap=3)
        words(c, (x + w / 2, y0 + high), f"{all_:.0f} mg" if all_ > 100 else f"{all_:.1f} mg", "ink", "above", 1)
        words(c, (x + w / 2, y0), names[k], pos="below", gap=3)
    words(c, (0.05, y0 + 0.15), "share of T", PROTEIN, gap=0)
    words(c, (0.05, y0 + high + 0.35), "all protein", "ink", gap=0)


@figure("b1-13-light-at-280", size=(FULL, 2.75), kind="graph",
        alt="Left, a curve of absorbance against wavelength from 240 to 310 nanometres. It rises from 0.8 to a top of 2.6 at 275 and falls to nearly zero at 305. "
            "Lines stand at 260 and 280. Right, pairs of bars at 260 and 280: protein with 1 gram per litre 1.8 and 2.5, DNA with 0.1 gram per litre 2.0 and 1.1.")
def light(c):
    page(c, FULL, 2.75)
    g = frame(c, 1.0, 1.25, 5.6, 4.6, (240, 310), (0, 3), range(240, 311, 10), (0, 1, 2, 3), "wavelength, nm", "absorbance")
    for x in (260, 280):
        c.segment(g(x, 0), g(x, CURVE[x]), color="muted", width=0.9, dash="dashed")
    c.path([g(*p) for p in smooth(list(CURVE), list(CURVE.values()))], color=PROTEIN, width=1.8)
    for x in (260, 280):
        c.circle(g(x, CURVE[x]), 0.07, fill=PROTEIN, color=None)
    lines(c, g(291, 2.45), ["lysozyme,", "1 g/L in 1 cm"], PROTEIN, gap=0)
    x0, y0, up = 8.2, 1.25, 4.6 / 3
    c.segment((x0, y0), (W - 0.1, y0), color="ink", width=1.0)
    sets = ((["protein,", "1 g/L"], PROTEIN, (1.78, 2.54)), (["DNA,", "0.1 g/L"], DNA, (2.0, 1.1)))
    for k, (t, colour, two) in enumerate(sets):
        for i, v in enumerate(two):
            x = x0 + 0.35 + 2.65 * k + 1.0 * i
            bar(c, x, y0, 0.8, up * v, colour, tint(colour, 0.55))
            words(c, (x + 0.4, y0 + up * v), f"{v:.1f}", "ink", "above", 1)
            words(c, (x + 0.4, y0), ("260", "280")[i], pos="below", gap=3)
        lines(c, (x0 + 1.25 + 2.65 * k, y0 + 4.95), t, colour, "center", 0)
    words(c, (x0 + 2.55, 0.3), "wavelength, nm", pos="center", gap=0)


def dye(x, top=1.5):
    """The blue of the known protein, invented: it goes flat because the dye runs out."""
    return top * x / (x + 1.4)


@figure("b1-13-dye-and-line", size=(0.95 * FULL, 2.85), kind="graph",
        alt="A graph of absorbance at 595 nanometres against protein in grams per litre from 0 to 1.6. A line through six open rings rises and bends. A cross at "
            "absorbance 0.45 leads down to 0.60 grams per litre. A second, lower line belongs to another protein. At the right are six small tubes, from pale to "
            "dark blue.")
def dye_line(c):
    page(c, 0.95 * FULL, 2.85)
    g = frame(c, 1.0, 1.25, 7.9, 4.9, (0, 1.6), (0, 0.9), (0, 0.4, 0.8, 1.2, 1.6), (0, 0.3, 0.6, 0.9), "protein, g/L", "absorbance at 595 nm")
    x = np.linspace(0, 1.6, 80)
    c.path([g(u, dye(u, 1.05)) for u in x], color=GREY, width=1.3, dash="dashed")
    c.path([g(u, dye(u)) for u in x], color=BLUE, width=1.8)
    known = [0.25 * k for k in range(1, 7)]
    for u in known:
        c.circle(g(u, dye(u)), 0.09, fill="white", color=BLUE, width=1.2)
    assert abs(dye(0.6) - 0.45) < 1e-9
    c.path([g(0, 0.45), g(0.6, 0.45), g(0.6, 0)], color=PROTEIN, width=1.1, dash="dashed")
    p = g(0.6, 0.45)
    for s in (1, -1):
        c.segment((p[0] - 0.13, p[1] - 0.13 * s), (p[0] + 0.13, p[1] + 0.13 * s), color=PROTEIN, width=1.8)
    words(c, g(0.62, 0.1), "0.60 g/L", PROTEIN)
    words(c, g(0.62, 0.79), "the known protein", BLUE, gap=0)
    words(c, g(1.0, 0.29), "another protein", GREY, gap=0)
    for k, u in enumerate(known):
        tx, ty = 10.0 + 1.05 * (k % 3), 4.1 - 2.3 * (k // 3)
        fill = tint(BLUE, 1 - 0.98 * dye(u))
        c.polygon([(tx, ty), (tx + 0.62, ty), (tx + 0.62, ty + 1.0), (tx, ty + 1.0)], fill=fill, color=None)
        c.path([(tx, ty + 1.45), (tx, ty), (tx + 0.62, ty), (tx + 0.62, ty + 1.45)], color="ink", width=1.0)
        words(c, (tx + 0.31, ty), f"{u:.2f}", pos="below", gap=2)
    words(c, (10.0, 0.75), "known, g/L", gap=0)


@figure("b1-13-books-of-a-purification", size=(FULL, 2.75), kind="graph",
        alt="Two graphs with the soup and four steps. Left, bars of the units: 10,000, 8800, 7744, 6815 and 5997. Right, the units per milligram as dots on a "
            "scale of powers of ten: 2.0, 5.3, 10.4, 196 and 300, with a broken line at 333 for pure T.")
def purification(c):
    page(c, FULL, 2.75)
    names = ("soup", "charge", "oil", "partner", "size")
    y0, h, half = 0.95, 4.6, 5.6
    words(c, (0.3, y0 + h + 0.95), "activity, units", "ink", gap=0)
    c.segment((0.3, y0), (0.3 + half, y0), color="ink", width=1.0)
    d = half / 5
    for i, (_, u) in enumerate(BOOKS):
        x = 0.3 + (i + 0.5) * d
        bar(c, x - 0.32 * d, y0, 0.64 * d, h * u / UNITS, PROTEIN, tint(PROTEIN, 0.55 if i else 0.8))
        words(c, (x, y0 + h * u / UNITS), "10,000" if i == 0 else f"{10 * round(u / 10)}", "ink", "above", 1)
        words(c, (x, y0), names[i], pos="below", gap=3)
    x0 = 7.75

    def at(v):
        return y0 + h * math.log10(v) / 3
    words(c, (x0 - 0.6, y0 + h + 0.95), "units per milligram", "ink", gap=0)
    c.segment((x0, y0), (x0, y0 + h), color="ink", width=1.0)
    for v in (1, 10, 100, 1000):
        c.segment((x0, at(v)), (x0 + half, at(v)), color="ink" if v == 1 else "light", width=1.0 if v == 1 else 0.7)
        c.text((x0 - 0.08, at(v)), str(v), pos="left", gap=3)
    c.segment((x0, at(333)), (x0 + half, at(333)), color=PROTEIN, width=1.0, dash="dashed")
    words(c, (x0 + 0.1, at(333) + 0.02), "T without any other protein: 333", PROTEIN, "above right", 0)
    dots = [(x0 + (i + 0.5) * d, at(u / m), u / m) for i, (m, u) in enumerate(BOOKS)]
    c.path([p[:2] for p in dots], color=PROTEIN, width=1.4)
    for i, (x, y, v) in enumerate(dots):
        c.circle((x, y), 0.1, fill=PROTEIN, color=None)
        words(c, (x, y), f"{v:.0f}" if v > 100 else f"{v:.1f}", "ink", "below right" if i < 4 else "below", 2)
        words(c, (x, y0), names[i], pos="below", gap=3)
    assert [f"{v:.3g}" for *_, v in dots] == ["2", "5.31", "10.4", "196", "300"]


@figure("b1-13-check-books", size=(0.95 * FULL, 2.4), kind="graph",
        alt="Two rows of bars for the start and three steps. Protein: 400, 100, 90 and 10 milligrams. Activity: 2000, 1800, 1750 and 1000 units.")
def check(c):
    page(c, 0.95 * FULL, 2.4)
    books(c, 0.95 * W, 2.4 * 2.54, ((400, 2000), (100, 1800), (90, 1750), (10, 1000)), ("start", "1", "2", "3"), 2000, 400)


@figure("b1-13-problem-lost-activity", size=(0.95 * FULL, 2.4), kind="graph",
        alt="Two rows of bars for the start and three steps. Protein: 600, 200, 150 and 30 milligrams. Activity: 3000, 2700, 900 and 800 units.")
def lost(c):
    page(c, 0.95 * FULL, 2.4)
    books(c, 0.95 * W, 2.4 * 2.54, ((600, 3000), (200, 2700), (150, 900), (30, 800)), ("start", "1", "2", "3"), 3000, 600)

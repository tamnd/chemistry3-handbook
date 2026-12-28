"""M3, Chapter 3, Sections 3.6 to 3.9 and the summary: four answers about one sample, how little is seen, and the cards of the lab."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m3_03 import (
    BLUE,
    CLAY,
    EDGE,
    GREY,
    RED,
    SEA,
    SHORE,
    SOFT,
    VIOLET,
    angle,
    bold,
    box,
    curve,
    data,
    foot,
    grey,
    hill,
    lines,
    page,
    panel,
    pattern,
    rows,
    say,
    scan,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


@figure("m3-03-what-each-one-is-blind-to", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table with four rows. Lines of a powder see the crystal, not a glass or a trace; the picture and the elements help. X-ray lines see the elements, not "
            "hydrogen and not the crystal; the balance and the lines help. The picture sees grains and holes, no names; the elements help. The balance sees "
            "what leaves, not what stays; the lines help.")
def blind(c):
    page(c, FULL, 3.1)
    x, y = [0.05, 3.2, 6.35, 10.15, 13.4], [0.1, 1.72, 3.34, 4.96, 6.58, 7.55]
    heads = ("instrument", "sees", "is blind to", "who helps")
    for i, word in enumerate(heads):
        say(c, (x[i] + x[i + 1]) / 2, 7.05, bold(word))
    table = [(["lines of", "a powder"], ["the crystal"], ["glass,", "a small trace"], ["elements,", "picture"], CLAY),
             (["X-ray lines"], ["the elements"], ["hydrogen,", "which crystal"], ["balance,", "lines"], SEA),
             (["picture"], ["grains, holes,", "borders"], ["names"], ["elements,", "lines"], BLUE),
             (["balance in", "the oven"], ["what leaves"], ["all that stays,", "names"], ["lines,", "elements"], VIOLET)]
    for k, row in enumerate(table):
        low, high, hue = y[3 - k], y[4 - k], row[4]
        c.path([(x[0], low), (x[-1], low), (x[-1], high), (x[0], high)], color=None, closed=True, fill=tint(hue, 0.93))
        c.path([(x[2], low), (x[3], low), (x[3], high), (x[2], high)], color=None, closed=True, fill="#E2E8F0")
        for i in range(4):
            words = row[i]
            rows(c, (x[i] + x[i + 1]) / 2, (low + high) / 2 + 0.21 * (len(words) - 1), words, step=0.42, color=hue if i == 0 else "ink")
    for v in y:
        c.segment((x[0], v), (x[-1], v), color=SHORE, width=0.8)
    for u in x:
        c.segment((u, y[0]), (u, y[-1]), color=SHORE, width=0.8)


@figure("m3-03-how-little", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A line of masses in steps of ten, from a tenth of a millionth of a millionth of a gram to 10 grams. Marked: one gram; the oven, 20 milligrams; a powder "
            "in the beam, 8 milligrams; a scan, 40 billionths of a gram; a thin piece, 4 times ten to the minus 13 grams.")
def little(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (-13, 1), (0, 1), box=(0.7, 1.35, 12.8, 5.0))
    c.segment(f(-13, 0), f(1, 0), color="ink", width=0.9)
    for k in range(-13, 2):
        c.tick(f(k, 0), (0, 1))
    for k, name in ((-12, r"$10^{-12}$ g"), (-9, r"$10^{-9}$ g"), (-6, r"$10^{-6}$ g"), (-3, r"$10^{-3}$ g"), (0, "1 g")):
        say(c, f(k, 0)[0], 0.95, name)
    marks = [(math.log10(4e-13), ["thin piece", r"$4 \times 10^{-13}$ g"], VIOLET, 3.0, 0), (math.log10(4e-8), ["scan", r"$4 \times 10^{-8}$ g"], BLUE, 3.0, 0),
             (math.log10(8e-3), ["powder in the beam", "8 mg"], CLAY, 2.5, -1.15), (math.log10(2e-2), ["oven", "20 mg"], SEA, 4.0, 0), (0, ["one", "gram"], EDGE, 2.5, 0.45)]
    for at, words, hue, up, side in marks:
        x = f(at, 0)[0]
        c.path([(x, 1.35), (x, up - 0.35) if not side else (x, up - 0.35)], color=hue, width=1.4)
        c.circle((x, 1.35), 0.1, n=30, fill=hue, color=hue)
        rows(c, x + side, up + 0.4, words, step=0.42, color=hue)
    c.arrow((6.2, 4.95), (f(math.log10(4e-13), 0)[0], 4.95), color=GREY, width=1.0)
    c.arrow((6.2, 4.95), (f(0, 0)[0], 4.95), color=GREY, width=1.0)
    say(c, 6.7, 5.3, "more than a million times a million")


@figure("m3-03-error-photograph-of-atoms", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three panels. In the first single balls in a box, crossed out in red. In the second a thin piece from the side, with columns of balls one below the other "
            "and electrons that come from above. In the third a dark field with one bright spot for each column.")
def photo(c):
    page(c, FULL, 2.4)
    for k, title in enumerate(("A photo of balls?", "From the side", "The picture")):
        panel(c, 0.05 + 4.5 * k, 0.1, 4.4 + 4.5 * k, 5.95, title)
    for i in range(5):
        for j in range(5):
            c.circle((0.72 + 0.75 * i, 1.35 + 0.75 * j), 0.33, n=40, fill=tint(CLAY, 0.6), color=CLAY, width=0.9)
    c.segment((0.45, 1.05), (4.0, 4.7), color=RED, width=2.6)
    c.segment((0.45, 4.7), (4.0, 1.05), color=RED, width=2.6)
    say(c, 2.2, 0.5, "not this")
    c.rounded_rect(4.95, 1.2, 8.55, 4.1, 0.05, color=EDGE, width=0.9, fill="#F1F5F9")
    for i in range(5):
        x = 5.3 + 0.725 * i
        for j in range(10):
            c.circle((x, 1.42 + 0.274 * j), 0.13, n=24, fill=tint(CLAY, 0.6), color=CLAY, width=0.7)
        c.arrow((x + 0.36, 5.2), (x + 0.36, 4.25), color=BLUE, width=0.9) if i < 4 else None
    say(c, 6.75, 0.5, "ion under ion")
    c.rounded_rect(9.45, 1.05, 13.0, 4.7, 0.02, color=EDGE, width=1.0, fill=grey(0.2))
    for i in range(5):
        for j in range(5):
            c.circle((9.78 + 0.725 * i, 1.4 + 0.735 * j), 0.13, n=24, fill=grey(0.9), color=None)
    say(c, 11.2, 0.5, "one spot, many ions")


def card(c, x, y, w, h, kind, what):
    """One card of the lab with its lower left corner at (x, y)."""
    c.rounded_rect(x, y, x + w, y + h, 0.08, color=SHORE, width=0.8, fill="white")
    if kind == "elements":
        names = {1: ("O", "Al"), 2: ("O", "Si"), 3: ("C", "O", "Ca")}[what]
        high = {"C": 0.35, "O": 0.6, "Al": 1.0, "Si": 1.0, "Ca": 1.0}
        f = foot(c, (x + 0.15, y + 0.3, x + w - 0.15, y + h - 0.15), 0, 4.2, (), words="", top=1.35)
        pattern(c, f, [(data.energies()[n][1] / 1000, high[n]) for n in names], SEA, wide=0.16)
        for n in names:
            p = f(data.energies()[n][1] / 1000, high[n])
            say(c, p[0] - (0.08 if n == "C" else 0) + (0.08 if n == "O" and what == 3 else 0), p[1] + 0.22, n)
    elif kind == "mass":
        f = ph.Frame(c, (0, 1000), (0, 1.35), box=(x + 0.3, y + 0.3, x + w - 0.2, y + h - 0.15))
        c.path([f(0, 1.3), f(0, 0), f(1000, 0)], color="ink", width=0.6)
        t = np.linspace(20, 1000, 300)
        m = curve("CaCO3", t) if what == 3 else np.ones(300)
        c.path(f.pts(t, m), color=VIOLET, width=1.6)
        words = r"$-$44 \%" if what == 3 else r"0 \%"
        say(c, *f(500, 0.45 if what != 3 else 0.5), words)
    elif kind == "lines":
        f = foot(c, (x + 0.2, y + 0.55, x + w - 0.2, y + h - 0.15), 15, 55, (20, 30, 40, 50), words="", top=1.1)
        if what == 2:
            pts = hill(f, top=0.55, at=angle(410.7))
            c.path([f(15, 0), *pts, f(55, 0)], color=None, closed=True, fill=tint(CLAY, 0.8))
            c.path(pts, color=CLAY, width=1.1)
        else:
            row = lines("Al2O3" if what == 1 else "CaCO3-calcite")
            if what == 3:
                row = row + [(at, 0.26 if at < 27 else 0.18) for at, _ in lines("CaCO3-aragonite")[1:3]]
            pattern(c, f, row, CLAY, wide=0.5, width=0.9)
    else:
        size, seed, holes = {1: (0.5, 4, 5), 3: (0.75, 9, 0)}.get(what, (0, 0, 0))
        if what == 2:
            c.rounded_rect(x + 0.15, y + 0.15, x + w - 0.15, y + h - 0.15, 0.02, color=EDGE, width=0.9, fill=grey(0.55))
            for r in (0.75, 1.15, 1.5):                                                     # the bowed steps of broken glass
                c.path([(x + 0.3 + r * math.cos(a), y + 0.3 + r * math.sin(a)) for a in np.linspace(0.25, 1.3, 30)], color=grey(0.85), width=0.9)
        else:
            scan(c, x + 0.15, y + 0.15, x + w - 0.15, y + h - 0.15, size, seed=seed, holes=holes)


@figure("m3-03-lab-four-letters", size=(FULL, 3.15), aspect="auto", kind="drawing",
        alt="Three rows of four cards. Solid 1: oxygen and aluminium, no loss, a row of thin lines, a picture of grains with holes. Solid 2: oxygen and silicon, no loss, "
            "one hill round 22 degrees, a smooth picture with three bowed steps. Solid 3: carbon, oxygen and calcium, a loss of 44 percent, a row with its strongest "
            "line at 29.4 degrees and two small lines at 26.2 and 27.2, a picture of coarse grains.")
def cards(c):
    page(c, FULL, 3.15)
    x, w = [0.75, 3.3, 5.85, 10.95], [2.45, 2.45, 5.0, 2.45]
    for k, name in enumerate(("elements", "mass", "lines", "picture")):
        say(c, x[k] + w[k] / 2, 7.6, bold(name))
    for row in (1, 2, 3):
        y = 7.2 - 2.35 * row
        say(c, 0.35, y + 1.12, bold(str(row)))
        for k, name in enumerate(("elements", "mass", "lines", "picture")):
            card(c, x[k], y, w[k], 2.25, name, row)


@figure("m3-03-summary-look-inside", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="From left to right: the question what is this; four boxes with the lines of a powder, the X-ray lines, the picture and the balance in the oven; then three "
            "boxes: settled, it is alumina; fits, grains that have grown together; open, whether it does its job.")
def summary(c):
    page(c, FULL, 2.5)
    box(c, 0.1, 2.5, 2.3, 3.8, ["What", "is this?"], fill=SOFT)
    four = (("which crystal?", "lines", CLAY), ("which elements?", "X-ray lines", SEA), ("what shape?", "picture", BLUE), ("what does heat do?", "balance", VIOLET))
    for k, (ask, tool, hue) in enumerate(four):
        y = 5.45 - 1.53 * k
        c.path([(2.3, 3.15), (2.75, 3.15), (2.75, y), (3.15, y)], color=GREY, width=0.9)
        c.rounded_rect(3.15, y - 0.6, 6.7, y + 0.6, 0.1, color=hue, width=1.0, fill=tint(hue, 0.92))
        say(c, 4.92, y + 0.22, ask)
        say(c, 4.92, y - 0.24, bold(tool), color=hue)
        c.path([(6.7, y), (7.3, y), (7.3, 3.15)], color=GREY, width=0.9)
    c.arrow((7.3, 3.15), (7.9, 3.15), color=GREY, width=1.0)
    for y, head, words, hue, dash in ((5.1, "settled", "it is alumina", SEA, "solid"), (3.15, "fits", "grown-together grains", BLUE, "solid"), (1.2, "open", "does it do its job?", RED, "dashed")):
        c.rounded_rect(7.95, y - 0.75, 13.3, y + 0.75, 0.1, color=hue, width=1.1, fill="white", dash=dash)
        say(c, 10.62, y + 0.25, bold(head), color=hue)
        say(c, 10.62, y - 0.25, words)

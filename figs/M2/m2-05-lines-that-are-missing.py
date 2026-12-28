"""M2, Chapter 5, Section 5.4: waves from two kinds of ions, the sum in the cell, and salt beside potassium chloride."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_05 import MARK, POTASH, SALT, data, draw, frame, lines, numbers, page
from chb.figlib import FULL, WIDE, figure, table
from chb.figlib import elements as el
from chb.figlib import physics as ph

NA, CL = 10, 18                                                       # electrons of the two ions
K, RB = 18, 36


def wave(c, x0, x1, y, size, color, width=1.1, dash="solid"):
    x = np.linspace(x0, x1, 160)
    c.path(np.stack([x, y + size * np.sin(4 * math.pi * (x - x0) / (x1 - x0))], axis=1), color=color, width=width, dash=dash)


@figure("m2-05-two-waves-in-step", size=(FULL, 3.0), panels=2, kind="drawing",
        alt="Two panels. For the numbers 200 each plane holds sodium and chloride ions, the two waves go up together, and their sum is "
            "large. For 111 planes of chloride and planes of sodium take turns, the waves are opposite, and the sum is small.")
def two_waves(a, b):
    for c, same, words in ((a, True, "200"), (b, False, "111")):
        c.view(-0.1, 6.5, -3.55, 4.0)
        c.text((3.2, 3.7), f"planes {words}", pos="center")
        for i in range(4):
            y = 2.9 - 0.72 * i
            c.segment((0.2, y), (6.2, y), color="muted", width=0.5)
            for j in range(8):
                s = ("Na" if (i + j) % 2 else "Cl") if same else ("Na" if i % 2 else "Cl")
                el.atom(c, (0.6 + 0.76 * j, y), s, r=0.19 if s == "Na" else 0.31, show="none")
        sign = 1 if same else -1
        k = 0.024
        for y, size, color, name in ((-0.3, CL, el.colour("Cl"), "Cl"), (-1.35, sign * NA, el.colour("Na"), "Na"), (-2.75, CL + sign * NA, "ink", "sum")):
            c.segment((1.3, y), (6.2, y), color="light", width=0.5)
            wave(c, 1.3, 6.2, y, k * size, color, width=1.6 if name == "sum" else 1.3)
            c.text((0.15, y), {"Cl": "Cl$^-$", "Na": "Na$^+$", "sum": "sum"}[name], pos="right", gap=0)


def chain(c, y, parts, words, total):
    """Arrows laid one after the other: up to the right, down to the left on the next line."""
    k = 7.4 / 112
    c.segment((2.9, y + 0.55), (2.9, y - 0.75), color="ink", width=0.5)
    at, low = 2.9, 0.0
    for size, symbol in parts:
        end = at + k * size
        if size < 0:
            low = -0.42
        c.arrow((at, y + low), (end, y + low), color=el.shade(el.colour(symbol)) if hasattr(el, "shade") else el.colour(symbol), width=2.2)
        at = end
    c.text((0.05, y), words, pos="right", gap=0)
    if abs(at - 2.9) > 0.01:
        c.segment((at, y + 0.4), (at, y - 0.7), color=MARK, width=0.8, dash="dashed")
    c.text((10.75, y - 0.1), total, pos="right", gap=0, color=MARK)


@figure("m2-05-sum-in-the-cell", size=(FULL, 2.3), kind="drawing",
        alt="Three rows of arrows. Sodium chloride 200: four arrows of 18 and four of 10 in one direction, sum 112. Sodium chloride 111: four "
            "of 18 to the right and four of 10 back, sum 32. Potassium chloride 111: four of 18 to the right and four of 18 back, sum 0.")
def cell_sum(c):
    page(c, FULL, 2.3)
    chain(c, 5.0, [(CL, "Cl")] * 4 + [(NA, "Na")] * 4, "NaCl, 200", "112")
    chain(c, 3.05, [(CL, "Cl")] * 4 + [(-NA, "Na")] * 4, "NaCl, 111", "32")
    chain(c, 1.1, [(CL, "Cl")] * 4 + [(-K, "K")] * 4, "KCl, 111", "0")


@figure("m2-05-slide-the-second-ion", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The strength of an odd plane in percent of an even one against the electrons of the positive ion. It falls from 8 percent at "
            "10 for sodium to zero at 18 for potassium and rises to 11 percent at 36 for rubidium.")
def slide(c):
    f = ph.Frame(c, (8, 38), (0, 14), box=(0, 0, 9.0, 4.6))
    f.axes("", "", xticks=range(10, 37, 4), yticks=range(0, 15, 2), over=0.2)
    c.text(f(23, -2.3), "electrons of the positive ion", pos="center")
    c.text(f(8, 14) + (0, 0.25), "odd plane, in percent of an even one", pos="right", gap=5)
    f.curve(lambda n: 100 * ((18 - n) / (18 + n)) ** 2, 8.5, 37.5, color=MARK)
    for n, words, pos in ((NA, "Na$^+$", "above right"), (K, "K$^+$", "above"), (RB, "Rb$^+$", "above left")):
        c.point(f(n, 100 * ((18 - n) / (18 + n)) ** 2), color=SALT if n == NA else POTASH, r=2.8)
        c.text(f(n, 100 * ((18 - n) / (18 + n)) ** 2), words, pos=pos, gap=5)


@figure("m2-05-salt-against-potash", size=(FULL, 3.3), kind="graph",
        alt="Computed patterns of sodium chloride above and potassium chloride below, from 20 to 80 degrees, with a dot for each measured "
            "strength. The dots lie near the peaks at small angles and under them at large ones. Potassium chloride has no dot for an odd line.")
def both(c):
    page(c, FULL, 3.3)
    for y, solid, color in ((4.75, "NaCl", SALT), (0.75, "KCl", POTASH)):
        f = frame(c, (2.0, y, 12.0, y + 3.0), 20, 80, range(20, 81, 10), numbers=y < 1, axis=y < 1, top=1.0)
        for s in (1, 10, 50, 100):
            c.path([f(20, math.sqrt(s / 100)), f(80, math.sqrt(s / 100))], color="light", width=0.4)
            c.label(f(20, math.sqrt(s / 100)), str(s), pos="left", gap=3, size="footnotesize", tick=True)
        rows, seen = lines(solid, 20, 80), lines(solid, 20, 80, measured=True)
        draw(c, f, rows, color)
        for _, at, s in seen:
            c.point(f(at, math.sqrt(s / 100)), color="ink", r=2.2)
        high = {k: math.sqrt(s / 100) for k, _, s in seen}
        lift = {k: max(0.0, high.get(k, 0) - math.sqrt(s / 100)) for k, _, s in rows}
        numbers(c, f, rows, lift=lift, gap=5, only=None if solid == "NaCl" else {k for k, _, _ in seen})
        c.text((0.0, y + 1.5), solid, pos="right", gap=0, color=color)


@figure("m2-05-fall-with-angle", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Three falling curves of the electrons that an ion seems to have against the angle from 0 to 120 degrees. The chloride ion falls "
            "from 18 to about 7, the potassium ion from 18 to about 8, the sodium ion from 10 to about 4. Potassium stays above chloride.")
def fall(c):
    f = ph.Frame(c, (0, 120), (0, 20), box=(0, 0, 9.0, 4.9))
    f.axes(r"2\theta", "f", r"{}^\circ", "electrons", xticks=range(0, 121, 20), yticks=range(0, 21, 5), over=0.2)
    for ion, color, words, at, pos in (("K1+", POTASH, "K$^+$", 44, "above right"), ("Cl1-", MARK, "Cl$^-$", 36, "below left"), ("Na1+", SALT, "Na$^+$", 36, "below left")):
        g = lambda x, ion=ion: data.scatter(ion, math.sin(math.radians(x / 2)) / data.RAY)
        f.curve(g, 0, 120, color=color)
        c.text(f(at, g(at)), words, pos=pos, gap=3, color=color)


@figure("m2-05-check-which-is-gone", size=(WIDE, 1.05), kind="drawing",
        alt="A table for iron with six columns, 100, 110, 111, 200, 210 and 211. The first row has the sums of the numbers, 1, 2, 3, 2, 3 "
            "and 4. The second row has question marks.")
def gone(c):
    ks = ("100", "110", "111", "200", "210", "211")
    t = table.Table(c, [[str(sum(int(i) for i in k)) for k in ks], ["?"] * 6], head=ks, left=["$h+k+l$", "line?"], widths=(1.1,) * 6, height=0.62)
    t.tint(row=1, color=MARK)


assert (CL + NA, CL - NA) == (28, 8) and round(100 * (8 / 28) ** 2, 1) == 8.2 and round(100 * (18 / 54) ** 2, 1) == 11.1

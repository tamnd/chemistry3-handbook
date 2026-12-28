"""M2, Chapter 6, Section 6.5: the two halves of a cut, a slide by one step, three faces, metal and salt, fluorite."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_06 import GOLD, MARK, MINUS, PLUS, R0, WRONG, block, halves, ion, page, plot
from chb.figlib import FULL, figure, tint


@figure("m2-06-halves-apart", size=(FULL, 2.5), kind="graph",
        alt="Left: two halves of salt with a gap between them. Right: the energy of the two halves against the gap. The whole sum starts at minus "
            "20 kilojoules for each mole of ions of the face, stands at minus 5 at a gap of 141 pm and near zero at 300 pm.")
def apart(c):
    page(c, FULL, 2.5)
    s = 0.86
    block(c, 0.75, 0.7, 6, 2, s, 0.38)
    block(c, 0.75, 3.95, 6, 2, s, 0.38)
    c.arrow((5.75, 1.56), (5.75, 3.95), both=True, width=0.7)
    c.text((5.8, 2.75), "gap", pos="right", gap=2)
    c.arrow((2.9, 5.3), (2.9, 6.1), color=WRONG, width=1.3)
    f = plot(c, (0, 350), (-35, 0), (8.4, 0.9, 12.6, 5.4))
    f.axes("", "", xticks=(0, 100, 200, 300), yticks=(-30, -20, -10, 0), over=0.12)
    c.text((8.4, 5.95), "energy (kJ/mol)", pos="center")
    c.text((10.5, 0.1), "gap (pm)", pos="center")
    xs = list(range(0, 351, 10))
    rows = [halves(gap=x / R0) for x in xs]
    f.curve((xs, [r[2] for r in rows]), color=MINUS, width=1.0, dash="dashed")
    f.curve((xs, [sum(r) for r in rows]), color=MARK, width=1.4)
    c.text(f(75, -20), "pull only", pos="right", gap=0, color=MINUS)
    c.text(f(125, -10.5), "all parts", pos="right", gap=0, color=MARK)
    c.point(f(0, sum(rows[0])), color=MARK, r=2.6)
    c.point(f(141, sum(halves(gap=0.5))), color=MARK, r=2.6)


@figure("m2-06-one-step-aside", size=(FULL, 2.5), kind="graph",
        alt="Left: the upper half of a piece of salt is moved to the side by one step, so that equal signs stand over each other. Right: the energy "
            "against the shift. It starts at minus 20, passes zero before half a step and ends at plus 47 kilojoules per mole.")
def aside(c):
    page(c, FULL, 2.5)
    s = 0.86
    block(c, 0.6, 1.3, 6, 2, s, 0.38)
    block(c, 0.6 + s, 1.3 + 2 * s, 6, 2, s, 0.38)
    c.arrow((0.45, 4.75), (0.45 + s, 4.75), color=WRONG, width=1.3)
    c.text((0.5 + s, 4.75), "one step", pos="right", gap=4, color=WRONG)
    c.segment((0.1, 1.3 + 1.5 * s), (6.3, 1.3 + 1.5 * s), color=WRONG, width=0.7, dash="dashed")
    f = plot(c, (0, 1), (-30, 50), (8.4, 0.9, 12.6, 5.4))
    f.axes("", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(-20, 0, 20, 40), over=0.12)
    c.text((8.4, 5.95), "energy (kJ/mol)", pos="center")
    c.text((10.5, 0.1), "shift (steps)", pos="center")
    xs = [k / 20 for k in range(21)]
    f.curve((xs, [sum(halves(shift=x)) for x in xs]), color=MARK, width=1.4)
    c.segment(f(0, 0), f(1, 0), color="ink", width=0.7)
    for x, words, pos in ((0, "-20", "below right"), (1, "+47", "above left")):
        v = sum(halves(shift=x))
        c.point(f(x, v), color=MARK, r=2.6)
        c.label(f(x, v), words, pos=pos, gap=4)


@figure("m2-06-faces-and-their-cost", size=(FULL, 2.55), panels=3, share=False, kind="drawing",
        alt="Salt from the side with a cut in three directions. On the face (100) plus and minus stand in turn and the planes are 282 pm apart. On "
            "(110) they also stand in turn, 199 pm apart. On (111) each plane has one kind of ion, 163 pm apart.")
def faces(a, b, d):
    s = 1.0
    for c, name, dist, words in ((a, "(100)", "282", "plus and minus"), (b, "(110)", "199", "plus and minus"), (d, "(111)", "163", "one kind of ion")):
        c.view(0, 5.6, 0, 6.6)
        c.label((2.8, 6.2), name, pos="center", gap=0)
        c.text((2.8, 0.9), f"{dist} pm apart", pos="center", gap=0)
        c.text((2.8, 0.3), words, pos="center", gap=0, color="mutedtext")
    for j in range(4):
        for i in range(5):
            ion(a, (0.8 + s * i, 1.9 + s * j), (i + j) % 2 == 0, 0.42)
    a.segment((0.1, 3.4), (5.5, 3.4), color=WRONG, width=1.3)
    h = s / math.sqrt(2)
    for j in range(5):
        for i in range(-1, 4):
            x = 1.0 + 2 * h * i + (h if j % 2 else 0) + 0.2
            if 0.3 < x < 5.3:
                ion(b, (x, 1.9 + h * j), j % 2 == 0, 0.36)
    for j in range(5):
        for i in range(-1, 4):
            x = 1.0 + 1.5 * i + 0.5 * (j % 3) + 0.2
            if 0.3 < x < 5.3:
                ion(d, (x, 1.9 + 0.72 * j), j % 2 == 0, 0.36)
    b.segment((0.1, 1.9 + 1.5 * h), (5.5, 1.9 + 1.5 * h), color=WRONG, width=1.3)
    d.segment((0.1, 1.9 + 1.5 * 0.72), (5.5, 1.9 + 1.5 * 0.72), color=WRONG, width=1.3)


@figure("m2-06-metal-bends-salt-breaks", size=(FULL, 2.55), panels=2, share=False, kind="drawing",
        alt="Two pieces before and after a slide by one step. In the metal the ions stand in a sea of charge and each one finds the same "
            "neighbours again. In the salt equal signs meet along the slide and the halves go apart.")
def metal(a, b):
    s = 0.92
    for c, is_metal in ((a, True), (b, False)):
        c.view(0, 6.4, 0, 6.2)
        for y0, shift in ((3.6, 0), (0.1, 1)):
            gap = 0.5 if (shift and not is_metal) else 0.0
            fill = tint(GOLD, 0.7) if is_metal else "white"
            c.polygon([(0.1, y0 - 0.1), (4.7, y0 - 0.1), (4.7, y0 + 1.63), (0.1, y0 + 1.63)], fill=fill, color="muted", width=0.5)
            x0, low = 0.1 + s * shift, y0 + 1.63 + gap
            c.polygon([(x0, low), (x0 + 4.6, low), (x0 + 4.6, low + 0.85), (x0, low + 0.85)], fill=fill, color="muted", width=0.5)
            for j in range(3):
                for i in range(5):
                    p = (0.55 + s * (i + (shift if j == 2 else 0)), y0 + 0.33 + 0.86 * j + (gap if j == 2 else 0))
                    if is_metal:
                        ion(c, p, True, 0.5)
                    else:
                        ion(c, p, (i + j) % 2 == 0, 0.38)
        c.arrow((6.1, 4.9), (6.1, 2.9), width=1.0)
    a.text((2.4, 6.45), "metal", pos="center", gap=0, color=MARK)
    b.text((2.4, 6.45), "salt", pos="center", gap=0, color=MARK)


@figure("m2-06-check-where-it-splits", size=(FULL, 2.2), kind="drawing",
        alt="Fluorite from the side in layers. Each layer of calcium has a layer of fluorine on both sides. Three possible cuts are marked: A between "
            "fluorine and calcium, B between two layers of fluorine, C between calcium and fluorine.")
def fluorite(c):
    page(c, FULL, 2.2)
    h, y = 0.62, 0.55
    order = (("F", 0), ("Ca", 1), ("F", 2), ("F", 0), ("Ca", 1), ("F", 2))
    heights = []
    for k, (kind, col) in enumerate(order):
        heights.append(y)
        for i in range(6):
            x = 2.1 + 1.5 * i + 0.5 * col
            ion(c, (x, y), kind == "Ca", 0.36 if kind == "F" else 0.45)
        c.label((1.2, y), rf"\mathrm{{{kind}}}", pos="center", gap=0, color=PLUS if kind == "Ca" else MINUS)
        y += h if (k % 3) < 2 else 1.25 * h
    for name, k in (("C", 1), ("B", 2), ("A", 3)):
        m = (heights[k] + heights[k + 1]) / 2
        c.segment((1.7, m), (11.6, m), color=WRONG, width=0.9, dash="dashed")
        c.text((11.7, m), name, pos="right", gap=2, color=WRONG)


@figure("m2-06-strips-to-slide", size=(FULL, 3.1), kind="drawing",
        alt="Four strips to copy. Two strips for salt with plus and minus signs in turn, and two strips for a metal with equal round marks. All marks "
            "have the same distance, and a ruler in quarters of a step stands under the first pair.")
def strips(c):
    page(c, FULL, 3.1)
    s = 1.3
    for row, (words, y, salt, first) in enumerate((("salt, upper half", 6.6, True, 1), ("salt, lower half", 5.1, True, 0), ("metal, upper half", 2.6, False, 0), ("metal, lower half", 1.1, False, 0))):
        c.rounded_rect(0.15, y - 0.6, 13.25, y + 0.6, 0.05, fill="white", color="ink", width=0.8)
        for i in range(8):
            p = (2.35 + s * i + (1.1 if i > 9 else 0), y)
            if salt:
                ion(c, p, (i + first) % 2 == 0, 0.42)
            else:
                ion(c, p, True, 0.6, mark=False)
            if row % 2:
                c.segment((p[0], y + 0.6), (p[0], y + 0.42), width=0.8)
                for q in (0.25, 0.5, 0.75):
                    if i < 7:
                        c.segment((p[0] + q * s, y + 0.6), (p[0] + q * s, y + 0.5), color="muted", width=0.6)
            else:
                c.segment((p[0], y - 0.6), (p[0], y - 0.42), width=0.8)
        c.text((0.2, y + (0.62 if row % 2 == 0 else -0.62)), words, pos="above right" if row % 2 == 0 else "below right", gap=2, color="mutedtext", size="footnotesize")

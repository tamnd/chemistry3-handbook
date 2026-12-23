"""I1, Chapter 3, Section 1: chlorine in water, one element that goes up and down, and the staircase."""

import numpy as np
from _i1_03 import DOWN, FINE, G, GOLD, MARK, PUSH, UP, near, page, signed, tex, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import particles as pa
from chb.figlib import physics as ph

CL = el.colour("Cl")
SHAPES = {"HClO": [("O", 0, 0), ("Cl", 1.15, 0), ("H", -0.32, 0.72)]}
R, T = 8.314462, 298.15
DG = G["Cl-(aq)"] + G["HClO(aq)"] - G["Cl2(aq)"] - G["H2O(l)"]
K = np.exp(-1000 * DG / (R * T))
assert round(DG, 2) == 19.06 and abs(K - 4.58e-4) < 1e-6


def turned(c0):
    """The share of the dissolved chlorine that has reacted: x^3 = K (c0 - x)."""
    a, b = 0.0, c0
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if x ** 3 < K * (c0 - x) else (a, x)
    return x / c0


@figure("i1-03-three-views-chlorine-water", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of chlorine in water. What you see: a closed bottle with a pale green liquid. What the particles do: "
            "four chlorine molecules, and beside them two chloride ions, two hydrogen ions and two molecules of hypochlorous "
            "acid. What the symbols say: chlorine and water, a double arrow, and the three products.")
def three_views_chlorine_water(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    see.polygon([(2.3, 0.7), (7.7, 0.7), (7.7, 5.4), (2.3, 5.4)], fill="#DDE9B4", color="none", width=0)
    see.path([(2.3, 5.9), (2.3, 0.7), (7.7, 0.7), (7.7, 5.9), (6.0, 7.1), (6.0, 7.7), (4.0, 7.7), (4.0, 7.1)], closed=True, width=1.3)
    see.segment((2.3, 5.4), (7.7, 5.4), width=0.8, color="#7F9440")
    see.polygon([(3.8, 7.6), (6.2, 7.6), (6.2, 8.6), (3.8, 8.6)], fill="#6B7280", width=1.0)
    see.polygon([(3.0, 1.9), (7.0, 1.9), (7.0, 3.9), (3.0, 3.9)], fill="white", width=0.7)
    see.text((5.0, 3.3), "chlorine", size=FINE)
    see.text((5.0, 2.5), "in water", size=FINE)
    for x, y, a in ((1.6, 7.7, 20), (6.6, 7.6, -35), (2.0, 1.7, 75), (7.9, 1.6, 10)):
        pa.molecule(do, (x, y), "Cl2", r=0.72, turn=a, show="none")
    for x, y in ((4.3, 7.5), (8.6, 4.7)):
        el.atom(do, (x, y), "Cl", r=0.8, show="symbol", charge=-1, size="scriptsize")
    for x, y in ((4.0, 1.6), (5.6, 4.3)):
        el.atom(do, (x, y), "H", r=0.52, show="symbol", charge=1, size="scriptsize")
    for x, y, a in ((2.4, 4.6, -20), (5.8, 1.7, 30)):
        pa.molecule(do, (x, y), "HClO", r=0.72, turn=a, show="none", shapes=SHAPES)
    symbols.label((5, 7.7), tex("Cl2") + "+" + tex("H2O"), pos="center", size="normalsize")
    symbols.arrow((4.6, 6.7), (4.6, 4.5), width=1.5)
    symbols.arrow((5.4, 4.5), (5.4, 6.7), width=1.5)
    symbols.label((5, 3.4), tex("H+") + "+" + tex("Cl-"), pos="center", size="normalsize")
    symbols.label((5, 2.0), "+" + tex("HClO"), pos="center", size="normalsize")


@figure("i1-03-up-and-down-at-once", size=(0.9 * FULL, 2.35), kind="drawing",
        alt="In the middle a chlorine molecule of two equal atoms, both with the number 0. From the upper atom an arrow goes up "
            "to hypochlorous acid, where chlorine has +1. From the lower atom an arrow goes down to a chloride ion with -1. "
            "A small dot marked with e minus goes from the upper atom to the lower one.")
def up_and_down(c):
    page(c, 0.9 * FULL, 2.35)
    for y, z in ((5.0, 1), (3.0, 0), (1.0, -1)):
        c.segment((1.5, y), (11.7, y), color="light", width=0.8)
        c.label((1.4, y), signed(z), pos="left", gap=3)
    c.arrow((1.45, 0.4), (1.45, 5.7), width=1.0)
    x = 4.4
    el.atom(c, (x - 0.5, 3.0), "Cl", r=0.56, show="symbol")
    el.atom(c, (x + 0.5, 3.0), "Cl", r=0.56, show="symbol")
    c.arrow((x + 0.95, 3.4), (8.3, 4.95), color=UP, width=2.2)
    c.arrow((x + 0.95, 2.6), (8.3, 1.05), color=DOWN, width=2.2)
    c.text((6.4, 4.75), "gives an electron", size=FINE, color=UP, pos="left", gap=2)
    c.text((6.4, 1.3), "takes an electron", size=FINE, color=DOWN, pos="left", gap=2)
    c.arrow((6.75, 3.8), (6.75, 2.2), width=1.1, dash="dashed")
    c.circle((6.75, 3.0), 0.24, fill="white", width=1.0)
    c.label((6.75, 3.0), r"e^-", pos="center", size=FINE)
    for dx, dy, s, r in ((0.0, 0, "O", 0.44), (0.86, 0, "Cl", 0.56), (-0.32, 0.48, "H", 0.27)):
        el.atom(c, (9.0 + dx, 5.0 + dy), s, r=r, show="symbol", size="scriptsize")
    el.atom(c, (9.4, 1.0), "Cl", r=0.62, show="symbol", charge=-1, size=FINE)
    c.label((10.55, 5.0), tex("HClO"), pos="right", gap=0)
    c.label((10.55, 1.0), tex("Cl-"), pos="right", gap=0)


@figure("i1-03-bookkeeping-of-one-element", size=(0.95 * FULL, 1.95), kind="drawing",
        alt="Oxidation numbers above the equation. Left: chlorine 0 twice, hydrogen +1, oxygen -2. Right: hydrogen +1, chloride "
            "-1, and in hypochlorous acid hydrogen +1, chlorine +1 and oxygen -2. Two brackets lead from the chlorine on the "
            "left to the two on the right: one electron taken, one electron given.")
def bookkeeping(c):
    w = 0.95 * FULL
    page(c, w, 1.95)
    y = 2.5
    row = [("Cl_2", "0", 1.35, True), ("+", "", 2.35, False), ("H_2", "+1", 3.3, False), ("O", "-2", 4.05, False),
           (r"\rightleftharpoons", "", 5.2, False), ("H^+", "+1", 6.4, False), ("+", "", 7.3, False), ("Cl^-", "-1", 8.25, True),
           ("+", "", 9.15, False), ("H", "+1", 10.05, False), ("Cl", "+1", 10.75, True), ("O", "-2", 11.5, False)]
    for s, z, x, hot in row:
        if hot:
            c.rounded_rect(x - 0.42, y - 0.36, x + 0.42, y + 1.12, 0.1, fill=tint(GOLD, 0.6), color="muted", width=0.6)
        c.label((x, y), rf"\mathrm{{{s}}}" if s[0].isalpha() else s, pos="center", size="normalsize")
        if z:
            c.label((x, y + 0.78), z, pos="center", size=FINE)
    c.path([(1.15, y - 0.5), (1.15, 1.35), (8.25, 1.35)], color=DOWN, width=1.5)
    c.arrow((8.25, 1.35), (8.25, y - 0.45), color=DOWN, width=1.5)
    c.text((4.7, 1.35), "one atom takes one electron", pos="below", gap=3, size=FINE, color=DOWN)
    c.path([(1.55, y + 1.2), (1.55, 4.1), (10.75, 4.1)], color=UP, width=1.5)
    c.arrow((10.75, 4.1), (10.75, y + 1.16), color=UP, width=1.5)
    c.text((6.15, 4.1), "one atom gives one electron", pos="above", gap=3, size=FINE, color=UP)
    c.text((6.15, 0.3), "Hydrogen stays at +1 and oxygen at $-2$.", size=FINE)


@figure("i1-03-share-that-turned", size=(0.9 * FULL, 2.6), kind="graph",
        alt="The share of the chlorine that has turned, against its concentration in steps of ten. It falls from nearly 100 "
            "percent at 0.0001 mol per litre over 86 percent at 0.01 to 33 percent at 0.09, where the points stand.")
def share(c):
    page(c, 0.9 * FULL, 2.6)
    f = ph.Frame(c, (-4, -1), (0, 100), box=(1.5, 1.0, 9.2, 5.8))
    f.axes(r"\text{chlorine}", r"\text{turned}", "mol/L", r"\%", xticks=(-4, -3, -2, -1), yticks=range(0, 101, 20),
           xticklabels=("0.0001", "0.001", "0.01", "0.1"))
    xs = np.linspace(-4, np.log10(0.09), 200)
    c.path([f(x, 100 * turned(10 ** x)) for x in xs], color=MARK, width=2.0)
    for c0, printed, digits, side in ((0.001, 99.8, 1, "below"), (0.01, 86, 0, "right"), (0.05, 46, 0, "right"), (0.09, 33, 0, "left")):
        p = f(np.log10(c0), 100 * turned(c0))
        c.point(p, r=3.0, color=PUSH)
        c.label(p, near(100 * turned(c0), printed, digits) + r"\,\%", pos=side, gap=6, size=FINE)


@figure("i1-03-element-staircase", size=(FULL, 3.0), kind="drawing",
        alt="A staircase for the oxidation number of chlorine, drawn to scale. Chloride at -1, chlorine at 0, hypochlorous "
            "acid and hypochlorite at +1, chlorous acid and chlorite at +3, chlorate at +5, perchlorate at +7. Beside the "
            "lowest step stands: only up. Beside the highest: only down.")
def staircase(c):
    page(c, FULL, 3.0)
    steps = ((-1, (tex("Cl-"),)), (0, (tex("Cl2"),)), (1, (tex("HClO"), tex("ClO-"))), (3, (tex("HClO2"), tex("ClO2-"))),
             (5, (tex("ClO3-"),)), (7, (tex("ClO4-"),)))
    k, y0, w, x0 = 0.66, 1.5, 1.95, 1.0
    pts = []
    for i, (z, names) in enumerate(steps):
        a, y = x0 + i * w, y0 + k * z
        c.polygon([(a, 0.25), (a + w, 0.25), (a + w, y), (a, y)], fill=tint(CL, 0.62 - 0.05 * i), color="none", width=0)
        pts += [(a, y), (a + w, y)]
        c.label((a + 0.08, y), signed(z), pos="below right", gap=3, size=FINE)
        for j, s in enumerate(names):
            c.label((a + w / 2 + 0.12, y + 0.08 + 0.5 * (len(names) - 1 - j)), s, pos="above", gap=2)
    c.path([(x0, 0.25), *pts, (x0 + 6 * w, 0.25)], closed=True, width=1.2)
    c.arrow((x0 - 0.45, y0 - k - 0.1), (x0 - 0.45, y0 + 1.6 * k), width=1.8, color=UP)
    c.text((x0 - 0.2, y0 + 1.9 * k + 0.2), "only up", size=FINE, color=UP, pos="above", gap=0)
    x = x0 + 5 * w - 0.35
    c.arrow((x, y0 + 7 * k + 0.55), (x, y0 + 5 * k + 0.9), width=1.8, color=DOWN)
    c.text((x - 0.15, y0 + 7 * k + 0.35), "only down", size=FINE, color=DOWN, pos="left", gap=0)

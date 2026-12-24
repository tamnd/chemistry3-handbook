"""P7, Chapter 2, fig:sit-bridge-of-equal-runners. Who carries the charge over the border, for a thin and a full bridge."""

from _p7 import CATION, STRUT, WATER, ion, page, tint
from _p7_numbers import MOLAR

from chb.figlib import BACK, FULL, figure

# The share of an ion is (what it carries) x (how much of it there is on its side).
ACID = 0.1 * MOLAR["H+"]
assert round(ACID / (0.1 * MOLAR["K+"])) == 5 and round(4.16 * MOLAR["K+"] / ACID) == 9


@figure("p7-02-bridge-of-equal-runners", size=(FULL, 2.6), kind="particles",
        alt="Two panels with acid at the left and potassium chloride at the right. Left panel, thin potassium chloride: five hydrogen ions "
            "go right for one potassium ion and one chloride ion that go left. Right panel, full solution: one hydrogen ion goes "
            "right, nine potassium ions and nine chloride ions go left side by side.")
def runners(c):
    page(c, FULL, 2.6)
    y0, y1 = 1.05, 5.4
    for x0, words, tone in ((0.2, "bridge with 0.1 mol/L", 0.9), (7.05, "bridge with 4.2 mol/L", 0.7)):
        xb, x1 = x0 + 2.4, x0 + 6.2
        c.path([(x0, y0), (xb, y0), (xb, y1), (x0, y1)], closed=True, color=None, fill=tint(CATION, 0.93), layer=BACK)
        c.path([(xb, y0), (x1, y0), (x1, y1), (xb, y1)], closed=True, color=None, fill=tint(WATER, tone), layer=BACK)
        c.segment((xb, y0), (xb, y1), color=WATER, width=0.8, dash="dashed")
        c.text((x0 + 1.2, y1), STRUT + "acid", pos="above", gap=1)
        c.text((xb + 1.9, y1), STRUT + "potassium chloride", pos="above", gap=1)
        c.text((x0 + 3.1, 0.6), STRUT + words)
        if x0 < 5:
            for k in range(5):
                y = y1 - 0.45 - 0.55 * k
                ion(c, xb - 0.5, y, 1, 0.19)
                c.arrow((xb - 0.25, y), (xb + 0.7, y), width=1.0)
            c.label((xb - 0.8, y1 - 1.55), r"\mathrm{H^+}", pos="left", gap=0)
            for sign, y, name in ((1, y0 + 1.0, r"\mathrm{K^+}"), (-1, y0 + 0.42, r"\mathrm{Cl^-}")):
                ion(c, xb + 0.6, y, sign, 0.19)
                c.arrow((xb + 0.35, y), (xb - 0.5, y), width=1.0)
                c.label((xb + 0.9, y), name, pos="right", gap=0)
        else:
            ion(c, xb - 0.5, y1 - 0.45, 1, 0.19)
            c.arrow((xb - 0.25, y1 - 0.45), (xb + 0.7, y1 - 0.45), width=1.0)
            c.label((xb - 0.8, y1 - 0.45), r"\mathrm{H^+}", pos="left", gap=0)
            for k in range(9):
                y = y1 - 0.95 - 0.39 * k
                ion(c, xb + 0.5, y, 1, 0.17)
                ion(c, xb + 0.98, y, -1, 0.17)
                c.arrow((xb + 0.28, y), (xb - 0.5, y), width=0.9)
            c.label((xb + 1.35, y1 - 2.2), r"\mathrm{K^+}\ \text{and}\ \mathrm{Cl^-},", pos="right", gap=0)
            c.text((xb + 1.35, y1 - 2.68), STRUT + "side by side", pos="right", gap=0)

"""P7, Chapter 1, fig:mob-borders-that-move. A border between two solutions goes down with the hydrogen ions."""

from _p7 import ANION, CATION, STRUT, WATER, ion, page, tint

from chb.figlib import BACK, FULL, figure

TOP, HIGH, LOW, FLOOR = 7.1, 5.2, 2.9, 0.7
W = 1.7


def grid(y0, y1, n):
    return [y0 + (y1 - y0) * (k + 0.5) / n for k in range(n)]


@figure("p7-01-borders-that-move", size=(FULL, 3.2), kind="apparatus",
        alt="A standing glass tube before and after. Before, the border between the upper liquid with slow plus ions and the lower "
            "liquid with hydrogen ions is at the upper mark. After, it is at the lower mark. The volume between the two marks is "
            "called V. The plus ions go down and the minus ions go up.")
def borders(c):
    page(c, FULL, 3.2)
    for x0, border, words in ((1.9, HIGH, "before"), (7.3, LOW, "after")):
        x1 = x0 + W
        c.path([(x0, border), (x1, border), (x1, TOP), (x0, TOP)], closed=True, color=None, fill=tint(WATER, 0.94), layer=BACK)
        c.path([(x0, FLOOR), (x1, FLOOR), (x1, border), (x0, border)], closed=True, color=None, fill=tint(WATER, 0.76), layer=BACK)
        c.segment((x0, FLOOR), (x0, TOP), width=1.1)
        c.segment((x1, FLOOR), (x1, TOP), width=1.1)
        c.segment((x0, border), (x1, border), color=WATER, width=1.6)
        for mark in (HIGH, LOW):
            c.segment((x0 - 0.35, mark), (x0, mark), width=1.0)
            c.segment((x1, mark), (x1 + 0.35, mark), width=1.0)
        for y in [FLOOR + 0.45 + 0.75 * k for k in range(9)]:
            if y > TOP - 0.2 or abs(y - border) < 0.25:
                continue
            ion(c, x0 + 0.5, y, 1, 0.2, light=y > border)
            ion(c, x1 - 0.5, y, -1, 0.2)
        c.text(((x0 + x1) / 2, 0.55), STRUT + words, pos="below", gap=0)
    c.text((1.5, 6.3), STRUT + "slow plus", pos="left", gap=0)
    c.text((1.5, 5.85), STRUT + "ions", pos="left", gap=0)
    c.label((1.45, 1.8), r"\mathrm{H^+}", pos="left", color=CATION)
    c.label((3.95, 1.8), r"\mathrm{Cl^-}", pos="right", color=ANION)
    c.brace((4.05, HIGH), (4.05, LOW), "V")
    c.arrow((5.05, 4.05), (6.6, 4.05), width=1.1)
    c.text((5.83, 4.2), STRUT + "charge $Q$", pos="above", gap=0)
    c.arrow((9.75, 6.6), (9.75, 5.3), color=CATION, width=1.3)
    c.text((9.95, 6.0), STRUT + "plus ions go down", pos="right", color=CATION, gap=0)
    c.arrow((9.75, 1.0), (9.75, 2.3), color=ANION, width=1.3)
    c.text((9.95, 1.6), STRUT + "minus ions go up", pos="right", color=ANION, gap=0)

"""P4, Chapter 9, fig:alo-ozone-forms. O + O2 + M give O3 + M."""

from _p4_09 import FULL, HOT, INK, M, SMALL, math, page, partner, text, tint

from chb.figlib import figure

H = 2.1


def oxygen(c, x, y, go=None):
    c.circle((x, y), 0.36, n=60, color=HOT, fill=tint(HOT, 0.75), width=1.1)
    text(c, x, y, "O", INK, size=SMALL)
    if go:
        n = math.hypot(*go)
        p = (x + 0.46 * go[0] / n, y + 0.46 * go[1] / n)
        c.arrow(p, (p[0] + go[0], p[1] + go[1]), color=HOT, width=1.2)


@figure("p4-09-ozone-forms", size=(FULL, H), kind="mechanism",
        alt="Left, an oxygen atom, an oxygen molecule of two atoms and a partner M fly towards one place. Right, a bent molecule of three oxygen atoms, and M flies away with a longer arrow.")
def ozone(c):
    page(c, FULL, H)
    y = 2.9
    oxygen(c, 1.1, y, go=(0.75, 0))
    text(c, 2.75, y, "+", INK)
    oxygen(c, 3.7, y + 0.18)
    oxygen(c, 4.28, y - 0.18)
    text(c, 5.25, y, "+", INK)
    partner(c, 6.6, y, 0.34, go=(-0.4, 0), width=0.9)
    c.arrow((7.35, y), (8.75, y), color=INK, width=1.4)
    a = math.radians(117 / 2)
    x0, d = 9.95, 0.68
    for s in (-1, 1):
        oxygen(c, x0 + s * d * math.sin(a), y - 0.15 - d * math.cos(a) + 0.2)
    oxygen(c, x0, y + 0.05 + 0.2)
    text(c, 11.15, y, "+", INK)
    partner(c, 11.85, y, 0.34, go=(0.8, 0.0), width=2.2)
    for x, words, col in ((1.35, "from a split O$_2$", INK), (4.0, "O$_2$", INK), (6.45, "M", M), (x0, "ozone, O$_3$", INK), (12.1, "M, faster", M)):
        text(c, x, 1.55, words, col, size=SMALL)
    text(c, 6.7, 0.65, "The new bond sets 106.5 kJ/mol free, and M carries a part of it away.", INK, size=SMALL)
    text(c, 6.7, 4.75, "O + O$_2$ + M $\\to$ O$_3$ + M", INK)

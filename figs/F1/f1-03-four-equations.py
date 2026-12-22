"""F1, Chapter 3, fig:bal-four-equations. Four equations for permanganate and hydrogen peroxide in acid. All four balance."""

from _f1_03 import BOTTLE, FAMILY, KMSHO, RED, table

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

A = table(BOTTLE, KMSHO)


@figure("f1-03-four-equations", size=(FULL, 1.9), kind="drawing",
        alt="Four equations below each other. Two units of potassium permanganate and three of sulfuric acid take 1, 3, 5 or 7 molecules of hydrogen "
            "peroxide and give 3, 4, 5 or 6 molecules of oxygen. Beside each equation stand the atoms of K, Mn, S, H and O, and they are the same on "
            "both sides.")
def four_equations(c):
    names = [ch.tex(s) for s in BOTTLE]
    xs = (0.1, 2.75, 5.05, 7.6, 10.2, 12.75, 14.45)
    for j, e in enumerate(KMSHO):
        c.label((16.2 + 0.95 * j, 6.4), rf"\mathrm{{{e}}}", pos="center")
    c.text((18.1, 7.2), "atoms on each side", pos="center")
    for i, (k, nu) in enumerate(FAMILY.items()):
        y = 5.4 - 1.5 * i
        for j, (x, name, n) in enumerate(zip(xs, names, nu, strict=True)):
            n = abs(n)
            hot = j in (1, 5, 6)
            c.label((x, y), str(n) if n > 1 or hot else "", pos="left", gap=0, color=RED if hot else "ink")
            c.label((x + 0.13, y), name, pos="right", gap=0)
        for x in (2.15, 4.45, 9.55, 12.15, 13.75):
            c.label((x, y), "+", pos="center")
        c.arrow((6.85, y), (7.5, y), width=1.0)
        into = [sum(-n * a for n, a in zip(nu, row, strict=True) if n < 0) for row in A]
        out = [sum(n * a for n, a in zip(nu, row, strict=True) if n > 0) for row in A]
        assert into == out == [2, 2, 3, 6 + 2 * k, 20 + 2 * k]
        for j, n in enumerate(into):
            c.label((16.2 + 0.95 * j, y), str(n), pos="center")
        if i:
            c.segment((-0.2, y + 0.75), (20.5, y + 0.75), color="light", width=0.7)
    c.view(-0.3, 20.7, 0.4, 7.6)

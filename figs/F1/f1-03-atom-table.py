"""F1, Chapter 3, fig:bal-atom-table. The atom table of the propane flame. A column is a molecule, and a row counts one element."""

from _f1_03 import BLUE, FLAME, PROPANE, RED, SHAPES

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them


@figure("f1-03-atom-table", size=(FULL, 2.6), kind="drawing",
        alt="A table with a molecule above each column: propane, oxygen, carbon dioxide, water. The row of carbon is 3, 0, 1, 0, the row of hydrogen "
            "8, 0, 0, 2, and the row of oxygen 0, 2, 2, 1. The column of propane is marked as one molecule, and the row of oxygen as one element.")
def atom_table(c):
    xs, ys = (3.2, 6.0, 8.6, 11.2), (3.6, 2.4, 1.2)
    c.rounded_rect(xs[0] - 0.75, 0.5, xs[0] + 0.75, 5.6, 0.15, color=BLUE, fill=tint(BLUE, 0.8), width=1.1)
    c.rounded_rect(1.0, ys[2] - 0.5, 12.2, ys[2] + 0.5, 0.15, color=RED, fill=None, width=1.3)
    for j, s in enumerate(FLAME):
        ch.molecule(c, (xs[j], 7.0), s, r=0.42, shapes=SHAPES)
        c.label((xs[j], 5.0), ch.tex(s), pos="center")
        for i in range(3):
            c.label((xs[j], ys[i]), str(PROPANE[i][j]), pos="center")
    for i, e in enumerate(("C", "H", "O")):
        el.atom(c, (0.2, ys[i]), e, r=0.32, show="mark")
        c.label((1.45, ys[i]), rf"\mathrm{{{e}}}", pos="center")
    c.segment((1.0, 4.35), (12.2, 4.35), width=0.8)
    c.text((13.0, ys[2]), "a row: where oxygen can be", pos="right", gap=0, color=RED)
    c.text((3.2, -0.2), "a column: one molecule of propane", pos="center", color=BLUE)
    c.view(-0.4, 20.6, -0.7, 8.0)

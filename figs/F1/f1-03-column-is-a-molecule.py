"""F1, Chapter 3, fig:bal-column. Four molecules with their atoms sorted by element: the four columns of the atom table."""

from _f1_03 import CHO, FLAME, PROPANE, SHAPES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them


@figure("f1-03-column-is-a-molecule", size=(FULL, 2.5), kind="particles",
        alt="Above, one molecule each of propane, oxygen, carbon dioxide and water. Below each, its atoms are sorted into rows for carbon, hydrogen and "
            "oxygen, and counted: 3, 8, 0 for propane, 0, 0, 2 for oxygen, 1, 0, 2 for carbon dioxide and 0, 2, 1 for water.")
def columns(c):
    names = (r"\mathrm{C_3H_8}", r"\mathrm{O_2}", r"\mathrm{CO_2}", r"\mathrm{H_2O}")
    xs, wide = (1.2, 9.2, 12.8, 16.5), (7.2, 3.0, 3.0, 3.0)
    for j, (m, x, w) in enumerate(zip(FLAME, xs, wide, strict=True)):
        mid = x + w / 2
        ch.molecule(c, (mid, 5.9), m, r=0.42, shapes=SHAPES)
        c.arrow((mid, 4.85), (mid, 4.15), width=1.0)
        for i, e in enumerate(CHO):
            y, n = 3.5 - 1.25 * i, PROPANE[i][j]
            for k in range(n):
                ch.molecule(c, (x + 0.35 + 0.8 * k, y), e, r=0.36)
            c.label((x + w - 0.2, y), str(n), pos="center")
        c.label((mid, 7.35), names[j], pos="center")
    for i, e in enumerate(CHO):
        y = 3.5 - 1.25 * i
        c.label((0.5, y), rf"\mathrm{{{e}}}", pos="center")
        if i:
            c.segment((0.2, y + 0.62), (19.4, y + 0.62), color="light", width=0.7)
    c.view(-0.2, 20.0, 0.3, 7.8)

"""A1, Chapter 6, fig:act-three-salts. The three constants of citric acid in three solutions."""

from _a1_06 import CITRIC, STRUT, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

INKS = ("#1D4ED8", "#B45309", "#86198F")


@figure("a1-06-three-salts-three-constants", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The three constants of citric acid at no salt, 0.1 mol/L and 1.0 mol/L. The first falls from 3.13 to 2.63, the second from 4.76 to 4.11, the third from "
            "6.40 to 5.34. The third falls most.")
def salts(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 2), (2, 7), box=(1.4, 1.15, 9.3, 6.1))
    f.axes("", "", xticks=(0, 1, 2), xticklabels=("", "", ""), yticks=range(2, 8), yticklabels=[str(k) for k in range(2, 8)],
           grid=True)
    for x, words in enumerate(("none", "0.1 mol/L", "1.0 mol/L")):
        c.text(f(x, 2) - (0, 0.32), STRUT + words)
    c.text((5.35, 0.2), STRUT + "salt in the solution", color="mutedtext")
    c.text((1.4, 6.55), r"$\mathrm{p}K$", pos="right", gap=0)
    for n, ink in enumerate(INKS):
        ys = [CITRIC[k][n] for k in (0.0, 0.1, 1.0)]
        c.path(f.pts((0, 1, 2), ys), color=ink, width=1.4)
        for x, y in enumerate(ys):
            dot(c, *f(x, y), ink, 0.1)
            c.text(f(x, y), f"{y:.2f}", pos=("above right", "above", "above")[x], color=ink)
        c.text(f(2, ys[-1]) + (0.45, 0), STRUT + rf"{('first', 'second', 'third')[n]} proton: falls by {ys[0] - ys[-1]:.2f}", pos="right", color=ink)

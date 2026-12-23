"""A1, Chapter 12, fig:elc-ruler-sheet. The sheet for the data lab, with two of the eight points."""

from _a1_12 import RIGHT, STRUT, W, borate, dot, gran, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TWO = [(v, 1e9 * y) for v, y in gran(borate()[-8:-6])]
assert [(v, f"{y:.2f}") for v, y in TWO] == [(34.6, "10.94"), (36.9, "9.27")]


@figure("a1-12-lab-gran-ruler", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="A sheet with squares. The axis of the volume goes from 30 to 56 mL, the other one from 0 to 12. Two dots are drawn in, 10.94 at 34.6 mL and 9.27 at 36.9 mL.")
def sheet(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (30, 56), (0, 12), box=(1.4, 1.1, W - 0.6, 8.1))
    for k in range(27):
        c.segment(f(30 + k, 0), f(30 + k, 12), color="light", width=0.4 if k % 2 else 0.9, layer=0)
    for k in range(25):
        c.segment(f(30, k / 2), f(56, k / 2), color="light", width=0.4 if k % 2 else 0.9, layer=0)
    c.arrow(f(30, 0), f(56, 0) + (0.3, 0), color="ink", width=1.0)
    c.arrow(f(30, 0), f(30, 12) + (0, 0.3), color="ink", width=1.0)
    for v in range(30, 57, 2):
        c.text(f(v, 0) + (0, -0.32), f"{v}", size="footnotesize")
    for y in range(0, 13):
        c.text(f(30, y) + (-0.12, 0), f"{y}", pos="left", gap=0, size="footnotesize")
    c.text((W - 0.6, 0.3), STRUT + "base added in mL", pos="left", gap=0)
    c.text((1.7, 8.5), STRUT + r"$V \cdot 10^{-\mathrm{pH}}$ in $10^{-9}$ mL", pos="right", gap=0)
    for v, y in TWO:
        dot(c, *f(v, y), RIGHT, 0.13)
        c.text(f(v, y), STRUT + f"{v} mL, {y:.2f}", pos="right", gap=8, color=RIGHT)

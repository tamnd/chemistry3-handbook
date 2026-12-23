"""S15, Chapter 10, fig:lit-three-views-cube. One mole of a gas in the three views."""

from _s15_10 import cube

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s15-10-three-views-cube", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="One mole of a gas in three views. What you see: an empty cube with an edge of 29.2 cm. What the particles do: a few molecules, far apart, that fly. What the symbols say: n is 1 mol, V is 24.79 L, N is 6.022 times ten to the 23.")
def draw(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.0)
    cube(see, 2.0, 2.6, 4.6)
    see.text((4.3, 1.5), "29.2 cm")
    v = ch.box(do, 1.0, 1.9, 9.0, 8.0)
    ch.fill(do, v, {"N2": 5}, r=0.4, seed=6, gap=1.2)
    do.text((5.0, 1.1), "few and far apart")
    symbols.label((5.0, 6.6), r"n = 1\,\mathrm{mol}", pos="center")
    symbols.label((5.0, 4.6), r"V = 24.79\,\mathrm{L}", pos="center")
    symbols.label((5.0, 2.6), r"N = 6.022 \times 10^{23}", pos="center")

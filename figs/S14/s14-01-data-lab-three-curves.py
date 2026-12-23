"""S14, Chapter 1, fig:tie-data-lab. Three curves without names. A is Cl2, B is H2, C is two argon atoms."""

from _s14_01 import MARK, PULL, PUSH, argon, chlorine, hydrogen, page, well

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s14-01-data-lab-three-curves", size=(FULL, 2.7), kind="graph",
        alt="Two graphs. In the left one curve A has its lowest point near 200 pm at minus 2.5 eV, curve B near 75 pm at minus 4.75 eV, and curve C lies on the "
            "line of zero. The right graph shows curve C with the energy axis stretched 250 times: its lowest point is near 375 pm at minus 0.012 eV.")
def three_curves(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 600), (-5, 1), box=(0.9, 0.8, 6.0, 6.0))
    f.axes("d", "E", "pm", "eV", xticks=range(0, 601, 100), yticks=range(-5, 2))
    well(f, chlorine, 120, 600, colour=PUSH, dash="dashed")
    well(f, hydrogen, 30, 600, colour=MARK)
    f.curve(argon, next(d for d in range(200, 400) if argon(d) < 1), 600, color=PULL, width=1.8)
    c.label(f(225, -2.2), "A", pos="below right", color=PUSH, math=False)
    c.label(f(85, -4.6), "B", pos="right", color=MARK, math=False)
    c.label(f(310, 0.55), "C", pos="right", color=PULL, math=False)
    g = ph.Frame(c, (0, 600), (-0.02, 0.004), box=(8.8, 0.8, 12.6, 6.0))
    g.axes("d", "E", "pm", "eV", xticks=(0, 200, 400, 600), yticks=(-0.02, -0.015, -0.01, -0.005, 0))
    well(g, argon, 300, 600, colour=PULL)
    c.label(g(400, -0.0125), "C", pos="below right", color=PULL, math=False)

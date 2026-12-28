"""B2, Chapter 11, fig:mtc-lab-toad. An empty graph for the ATP and the oxygen of the toads."""

from _b2_11 import GREY, Plot, page, per_atp, say
from chb.figlib import FULL, figure

H = 3.4


@figure("b2-11-yield-of-toads", size=(FULL, H), kind="graph",
        alt="An empty graph with fine lines. The oxygen in nanomoles of atoms goes from 0 to 25 to the right, and the ATP in nanomoles from 0 to 25 "
            "upwards. A grey line from the origin with the slope 1.64 is the limit for a closed wall.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.6, 1.4, 12.6, 7.75), (0, 25), (0, 25))
    p.axes(range(0, 26, 5), range(0, 26, 5), "oxygen, nmol of atoms in a minute for a milligram", "ATP, nmol in a minute for a milligram", grid=True)
    for v in range(5, 26, 5):
        p.upright(v, color="#D5D9DE", width=0.5, dash="solid")
    slope = 6 / per_atp()
    p.points((0, 24 / slope), (0, 24), GREY, 1.6, "dashed")
    say(c, p.u(15.2), p.v(23.3), "limit: 1.64 ATP for one atom", "right", GREY)
    say(c, p.u(24.6), p.v(1.3), "put in six points", "left", "mutedtext")

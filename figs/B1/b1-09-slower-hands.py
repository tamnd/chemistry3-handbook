"""B1, Chapter 9, fig:inh-slower-hands. The rate against the substrate with a brake on another seat, at 0, 1 and 3 times its K_I."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import dot, line, plain, say
from _b1_09 import BRAKE, FREE, other
from chb.figlib import FULL, figure

AMOUNTS = ((0, FREE, "solid", "no brake"), (1, BRAKE, "solid", r"1 $K_\mathrm{I}$"), (3, "#7F1D1D", "dashed", r"3 $K_\mathrm{I}$"))


@figure("b1-09-slower-hands", size=(FULL, 3.0), kind="graph",
        alt="Three curves of the rate against the amount of substrate, up to 20 times K M. They rise towards dashed lines at 1, at a half and at a quarter. The dots at half of each height stand one above the other at 1 on the lower axis.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.35, 1.35, 9.3, 5.3, (0, 20), (0, 1.05), (0, 1, 5, 10, 15, 20), (0, 0.25, 0.5, 0.75, 1), r"substrate in units of $K_\mathrm{M}$", "rate as a share of the highest rate without a brake", fx=plain, fy=plain)
    c.segment(at(1, 0.5), at(1, 0), color="ink", width=0.9, dash="dashed")
    for i, ink, dash, words in AMOUNTS:
        top = 1 / (1 + i)
        c.segment(at(0, top), at(20, top), color=ink, width=0.9, dash="dashed")
        line(c, at, lambda s, q=i: other(s, q), 0, 20, ink, 2.2, dash, power=2)
        assert abs(other(1, i) - top / 2) < 1e-12
        dot(c, at(1, top / 2), ink, 0.11)
        say(c, (at(20, 0)[0] + 0.15, at(0, other(20, i))[1]), words, "right", ink)

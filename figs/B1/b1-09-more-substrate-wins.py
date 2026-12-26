"""B1, Chapter 9, fig:inh-more-wins. The rate against the substrate with a brake on the same seat, at 0, 2 and 5 times its K_I."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import dot, line, plain, say
from _b1_09 import BRAKE, FREE, same
from chb.figlib import FULL, figure

AMOUNTS = ((0, FREE, "solid", "no brake"), (2, BRAKE, "solid", r"2 $K_\mathrm{I}$"), (5, "#7F1D1D", "dashed", r"5 $K_\mathrm{I}$"))


@figure("b1-09-more-substrate-wins", size=(FULL, 3.0), kind="graph",
        alt="Three curves of the rate against the amount of substrate, up to 30 times K M. All rise towards the same dashed line at the top. The dots at half of the height lie at 1, 3 and 6 on the lower axis, "
            "for no brake, a brake at 2 times and a brake at 5 times its K I.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.35, 1.35, 9.3, 5.3, (0, 30), (0, 1.05), (0, 1, 3, 6, 10, 20, 30), (0, 0.5, 1), r"substrate in units of $K_\mathrm{M}$", "rate as a share of the highest rate", fx=plain, fy=plain)
    c.segment(at(0, 1), at(30, 1), color="muted", width=0.9, dash="dashed")
    c.segment(at(0, 0.5), at(6, 0.5), color="muted", width=0.9, dash="dashed")
    for i, ink, dash, words in AMOUNTS:
        line(c, at, lambda s, q=i: same(s, q), 0, 30, ink, 2.2, dash, power=2)
        assert abs(same(1 + i, i) - 0.5) < 1e-12
        c.segment(at(1 + i, 0.5), at(1 + i, 0), color=ink, width=0.9, dash="dashed")
        dot(c, at(1 + i, 0.5), ink, 0.11)
        x, y = at(30, same(30, i))
        say(c, (x + 0.15, y + {0: 0.12, 2: -0.05, 5: -0.1}[i]), words, "right", ink)

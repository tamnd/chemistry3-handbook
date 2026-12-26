"""P7, Chapter 12, fig:pou-two-lines-cross. Iron gives, oxygen takes, and one point has both."""

from _p7 import page
from _p7_12 import A1, B1, CEILING, MARK, OXIDIZED, current, rest, say

from chb.figlib import FULL, figure

E = rest(CEILING)


@figure("p7-12-two-lines-cross", size=(FULL, 3.0), kind="graph",
        alt="The size of a current on a scale of powers of ten against the potential from -0.7 to 0.5 volts. A solid line rises: iron dissolves. A dashed line is level at 21.6 and falls at "
            "the right: oxygen takes electrons. They cross at -0.453 volts. Arrows show that the potential comes back to the crossing from both sides.")
def cross(c):
    page(c, FULL, 3.0)
    f = current(c, (1.6, 1.2, 12.9, 6.7))
    g = f.lines(c)
    c.circle(g, 0.12, color="accent", fill="accent", layer=MARK)
    c.segment(f.at(E, 0.1), g, width=0.7, dash="dashed", color="muted")
    say(c, f.at(E + 0.012, 0.14), "−0.453 V", pos="right", gap=1)
    say(c, f.at(-0.30, 300), "iron dissolves", pos="right", gap=6, color=OXIDIZED)
    say(c, f.at(-0.13, CEILING * 1.05), "oxygen takes electrons", pos="above right", gap=2, color="#86198F")
    say(c, f.at(-0.66, CEILING * 1.05), "21.6", pos="above right", gap=2)
    c.arrow(f.at(E + 0.2, 7), f.at(E + 0.035, 7), width=1.1, color="accent")
    c.arrow(f.at(E - 0.19, 7), f.at(E - 0.075, 7), width=1.1, color="accent")
    say(c, f.at(E + 0.21, 7), "electrons pile up", pos="right", gap=2)
    assert abs(A1 + B1 * 1.334 - E) < 1e-3

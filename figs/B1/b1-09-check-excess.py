"""B1, Chapter 9, fig:inh-check-excess. The rate with a brake as a share of the rate without it, against the substrate, for two brakes."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import line, plain, say
from _b1_09 import BRAKE, other, same
from chb.figlib import FULL, figure


@figure("b1-09-check-excess", size=(FULL, 2.7), kind="graph",
        alt="A ratio from 0 to 1 against the substrate from 0 to 40 times K M. Line 1 is level at 0.40. Line 2 starts at 0.25, crosses line 1 near the left end, and climbs to 0.93.")
def draw(c):
    page(c, FULL, 2.7)
    at = graph(c, 1.35, 1.35, 9.6, 4.55, (0, 40), (0, 1.05), (0, 10, 20, 30, 40), (0, 0.25, 0.5, 0.75, 1), r"substrate in units of $K_\mathrm{M}$", "rate with the brake divided by the rate without it", fx=plain, fy=plain)
    c.segment(at(0, 1), at(40, 1), color="muted", width=0.9, dash="dashed")
    level = lambda s: other(s + 1e-9, 1.5) / same(s + 1e-9)                                # noqa: E731
    climb = lambda s: same(s + 1e-9, 3) / same(s + 1e-9)                                   # noqa: E731
    assert abs(level(0) - 0.4) < 1e-9 and abs(level(40) - 0.4) < 1e-9 and abs(climb(0) - 0.25) < 1e-6 and abs(climb(40) - 41 / 44) < 1e-9
    line(c, at, level, 0, 40, "#1D4ED8", 2.2)
    line(c, at, climb, 0, 40, BRAKE, 2.2, power=2)
    say(c, (at(40, 0)[0] + 0.15, at(0, 0.4)[1]), "brake 1", "right", "#1D4ED8")
    say(c, (at(40, 0)[0] + 0.15, at(0, climb(40))[1]), "brake 2", "right", BRAKE)

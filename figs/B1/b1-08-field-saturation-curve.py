"""B1, Chapter 8, fig:mmk-curve. The law without units: the share of the highest rate against S in multiples of K_M."""

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import dot, law, line, say
from chb.figlib import FULL, figure

POINTS = ((1, "half", 1 / 2), (3, "three quarters", 3 / 4), (9, "90 percent", 9 / 10))


@figure("b1-08-field-saturation-curve", size=(FULL, 3.0), kind="graph",
        alt="A curve that starts steeply at zero and bends to a dashed line at 100 percent. It passes 50 percent at one times K M, 75 percent at three times and 90 percent at nine times K M.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.5, 1.35, 11.3, 5.35, (0, 12), (0, 110), range(0, 13), range(0, 101, 25), r"substrate, in multiples of $K_\mathrm{M}$", r"rate, in percent of $r_\mathrm{max}$")
    c.segment(at(0, 100), at(12, 100), color="ink", width=1.0, dash="dashed")
    line(c, at, lambda s: 100 * law(s), 0, 12, PROTEIN, 2.4, power=1.6)
    for s, word, y in POINTS:
        assert abs(law(s) - y) < 1e-12
        c.segment(at(s, 0), at(s, 100 * y), color="ink", width=0.9, dash="dotted")
        dot(c, at(s, 100 * y), "ink", 0.11)
        p = at(s, 100 * y)
        say(c, (p[0] + 0.1, p[1] - (0.35 if s == 9 else 0.12)), word)
    c.arrow(at(10.7, 90), at(10.7, 100), color="muted", width=0.9, both=True)
    c.segment(at(9, 90), at(10.9, 90), color="muted", width=0.7)
    say(c, at(10.75, 95), "10", colour="mutedtext")

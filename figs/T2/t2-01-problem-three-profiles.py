"""T2, Chapter 1, fig:stw-problem-three-profiles. Three profiles of a closed vessel at three times, computed; the areas under them are equal."""

from _t2 import MOLECULES, STILL, SUGAR, WATER, says, words
from _t2_01 import graph, math, page

from chb.figlib import FULL, figure

def side(x, t, n=8):
    """The profile when the left half of a closed vessel of the length 1 was full; t is D times the time over the length squared."""
    part = lambda q: math.sin(q / 2) * math.cos(q * x) * math.exp(-q * q * t) * 2 / q              # noqa: E731
    return 0.5 + sum(part(math.pi * k) for k in range(1, 16 * n, 2))
CURVES = (("I", 0.22, WATER, "solid", (0.03, 0.62)), ("II", 0.002, SUGAR, "solid", (0.40, 0.98)), ("III", 0.05, MOLECULES, "dashed", (0.03, 0.80)))
assert all(abs(sum(side((k + 0.5) / 400, t) for k in range(400)) / 400 - 0.5) < 1e-6 for _, t, *_ in CURVES)


@figure("t2-01-problem-three-profiles", size=(FULL, 2.7), kind="graph",
        alt="Three curves over the length of a closed vessel. Curve II is a steep fall in the middle, curve III is a gentle slope, "
            "and curve I is nearly level. All three have the same area.")
def views(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.4, 1.4, 12.4, 5.7), (0, 1), (0, 1.12), [], [0, 0.5, 1], "", "share of the first concentration")
    words(c, 6.9, 0.9, "place in the closed vessel, from wall to wall")
    c.segment((1.4, 1.4), (1.4, 5.7), color=STILL, width=2.6)
    c.segment((12.4, 1.4), (12.4, 5.7), color=STILL, width=2.6)
    for name, t, ink, dash, at in CURVES:
        c.path([g(k / 200, side(k / 200, t)) for k in range(201)], color=ink, width=2.0, dash=dash)
        words(c, *g(*at), name, pos="right", colour=ink)
    says(c, 13.2, 0.3, "computed")

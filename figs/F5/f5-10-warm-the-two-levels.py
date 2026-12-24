"""F5, Chapter 10: the share of the upper level against the temperature."""

import math

from _f5_10 import CHOSEN, UPPER, Dice, Frame, page, says, two_levels

from chb.figlib import FULL, figure


@figure("f5-10-warm-the-two-levels", size=(FULL, 2.7), kind="graph",
        alt="The share of the upper level against the temperature in units of the gap. The curve stays near 0 up to about 0.2, rises to 0.27 at 1 and 0.38 at 2, and "
            "then comes slowly nearer to a dashed line at one half, which it does not reach. Ten dots from the program lie on the curve.")
def warm(c):
    page(c, FULL, 2.7)
    f = Frame(c, (1.15, 1.05, 13.2, 6.15), (0, 5), (0, 0.56), range(6), (0, 0.1, 0.2, 0.3, 0.4, 0.5), xlabel="temperature: $k_\\mathrm{B}T$ in units of the gap",
              ylabel="share on the upper level")
    share = [(0.018, 0.25), (0.119, 0.5), (0.269, 1), (0.378, 2), (0.438, 4)]
    assert all(round(1 / (1 + math.exp(1 / t)), 3) == q for q, t in share)
    f.line([(0, 0.5), (5, 0.5)], color=UPPER, width=1.2, dash="dashed")
    says(c, 1.5, f(0, 0.5)[1] + 0.27, "one half: as many up as down", color=UPPER)
    f.line([(0, 0), (0.05, 0)] + [(t / 100, 1 / (1 + math.exp(100 / t))) for t in range(6, 501, 2)], color="ink", width=1.6)
    for t in (0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5):
        q = two_levels(1 / t, 20000, Dice(10))
        assert abs(q - 1 / (1 + math.exp(1 / t))) < 0.015
        c.circle(f(t, q), 0.1, n=20, color=CHOSEN, width=0.8, fill=CHOSEN)
    says(c, 6.4, 2.75, ["line: the formula", "dots: the program, 20,000 moves each"])

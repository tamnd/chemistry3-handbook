"""F3, Chapter 6, fig:prp-problem-light. How well A is known when the share T of the light is known to 0.005."""

from math import log10

from _f3_06 import MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def percent(t, u=0.005):
    """Half the distance between the results for t - u and t + u, in percent of A."""
    return 100 * (log10(t + u) - log10(t - u)) / 2 / -log10(t)


assert f"{percent(0.9):.1f} {percent(0.37):.1f} {percent(0.02):.1f}" == "5.3 1.4 6.5"
assert min(range(5, 96), key=lambda i: percent(i / 100)) in (36, 37, 38)


@figure("f3-06-problem-light", size=(FULL * 0.85, 2.5), aspect="auto", kind="graph",
        alt="A curve like a valley. For a share of 0.02 of the light the uncertainty of A is 6.5 percent. It falls quickly, is lowest with 1.4 percent near a "
            "share of 0.37, stays below 2.5 percent between 0.1 and 0.7, and rises to 5.3 percent at 0.90 and further beyond.")
def problem_light(c):
    f = ph.Frame(c, (0, 1), (0, 8))
    f.axes("", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], yticks=(0, 2, 4, 6, 8), over=(0, 0))
    c.text(f(0.5, -1.35), "share $T$ of the light that comes through")
    c.text(f(0, 8.7), r"uncertainty of $A$, in \%", pos="right", gap=0)
    c.path([f(t, percent(t)) for t in (0.0165 + 0.001 * i for i in range(910)) if percent(t) <= 8], width=1.7, color=READ)
    for t, word, dx, dy in ((0.02, "0.02", 0.02, 0.1), (0.37, "0.37", -0.035, -0.75), (0.9, "0.90", -0.1, 0.1)):
        c.point(f(t, percent(t)), r=3.0, color=MEAN)
        c.text(f(t + dx, percent(t) + dy), word, pos="right", gap=0, color=MEAN)


assert percent(0.1) < 2.5 and percent(0.7) < 2.5

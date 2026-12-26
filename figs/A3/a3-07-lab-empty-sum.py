"""A3, Chapter 7, fig:ift-empty-sum. An empty graph with 24 places for the sum."""

from _a3_07 import frame, line, page, say
from chb.figlib import FULL, figure


@figure("a3-07-lab-empty-sum", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="An empty graph with 24 places on the lower axis, 0 to 23, and lines at the heights from minus 5 to 5. Under the graph is a row of 24 empty boxes.")
def lab_empty_sum(c):
    page(c, FULL, 3.0)
    g = frame(c, (-0.5, 23.5), (-5, 5), (0.75, 2.1, 13.35, 7.4))
    for v in range(-5, 6):
        line(c, g, -0.5, v, 23.5, v, hue="muted" if v == 0 else "light", width=1.0 if v == 0 else 0.7)
        say(c, 0.6, g(0, v)[1], f"$-{-v}$" if v < 0 else str(v), pos="left", small=True, hue="muted")
    for j in range(24):
        line(c, g, j, -5, j, 5, width=0.6)
        x = g(j, 0)[0]
        say(c, x, 1.8, str(j), small=True, hue="muted")
        c.polygon([(x - 0.262, 0.75), (x + 0.262, 0.75), (x + 0.262, 1.45), (x - 0.262, 1.45)], fill="white", color="muted", width=0.8)
    say(c, 7.05, 0.35, "the sum at each place", small=True, hue="muted")

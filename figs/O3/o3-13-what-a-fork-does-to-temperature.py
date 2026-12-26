"""O3, Chapter 13: what a fork does to temperature."""

import math

from _o3_13 import Graph, balls, computed, lines, model, page
from chb.figlib import FULL, figure


@figure("o3-13-what-a-fork-does-to-temperature", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A graph of the share of the left product in percent against the temperature from 200 to 500 K. A falling curve for "
            "two passes goes from 89 to 70. A row of open points for one pass and a fork stays level at 80. They cross at 298 K.")
def what_a_fork_does_to_temperature(c):
    page(c, FULL, 2.45)
    g = Graph(c, (190, 510), (50, 100), (1.8, 1.25, 7.4, 4.1), (200, 300, 400, 500), [(v, str(v)) for v in (50, 60, 70, 80, 90, 100)],
              "temperature in K", "left product, percent")
    gap = balls.R * 298.15 * math.log(4)
    two = [(t, 100 / (1 + math.exp(-gap / balls.R / t))) for t in range(200, 501, 10)]
    assert (round(two[0][1]), round(two[-1][1])) == (89, 70)
    c.path([g(*p) for p in two], color="#4C5FA8", width=1.7)
    one = [(t, 100 * balls.share(400, t, 38)) for t in range(200, 501, 50)]
    assert all(79 <= s <= 80.01 for _, s in one)
    c.path([g(*p) for p in one], color="#8A6A2B", width=1.4, dash="dashed")
    for p in one:
        computed(c, *g(*p), colour="#8A6A2B", r=0.09)
    lines(c, 9.55, g(0, 80)[1] + 0.05, ["one pass and a fork,", "slant 38°"], "#8A6A2B", pos="right")
    lines(c, 9.55, g(0, 68)[1] - 0.1, ["two passes, 3.4 kJ/mol", "apart"], "#4C5FA8", pos="right")
    model(c, 13.2, 5.6)

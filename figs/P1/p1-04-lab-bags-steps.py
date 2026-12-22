"""P1, Chapter 4, fig:nuc-lab-bags-steps. A simulated run of the lab with the paper bags: what the coins in five bags weigh,
on the steps of one coin, and three bags that hold only even numbers. The coins scatter like the 2000 coins of one euro
that Shkedy, Aerts and Callaert weighed (the MEAN and SPREAD of _p1_02); an empty bag has 3.1 g with a spread of 0.12 g;
the scale is wrong by 0.01 g."""

import random

from _p1_02 import MEAN, SPREAD
from _p1_04 import NEG, POS

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

RND = random.Random(4)


def run(counts):
    """For each bag: the number of coins, the empty bag, the full bag, and the difference, as the scale shows them."""
    out = []
    for n in counts:
        empty = round(RND.gauss(3.1, 0.12), 2)
        coins = sum(RND.gauss(MEAN, SPREAD) for _ in range(n))
        full = round(empty + coins + RND.gauss(0, 0.01), 2)
        out.append((n, empty, full, round(full - empty, 2)))
    return out


FIVE, EVEN = run((5, 2, 6, 3, 3)), run((4, 2, 6))
# the table of the text
assert [b[1:] for b in FIVE] == [(3.10, 40.78, 37.68), (2.99, 18.00, 15.01), (3.08, 48.30, 45.22), (3.03, 25.59, 22.56),
                                (3.14, 25.62, 22.48)]
assert [b[3] for b in EVEN] == [30.10, 15.07, 45.08]
UNIT = sum(b[3] for b in FIVE) / sum(b[0] for b in FIVE)
PAIR = sum(b[3] for b in EVEN) / sum(b[0] / 2 for b in EVEN)
assert f"{UNIT:.2f} {PAIR:.2f}" == "7.52 15.04"
assert all(abs(b[3] / UNIT - b[0]) < 0.02 for b in FIVE) and all(abs(b[3] / PAIR - b[0] / 2) < 0.02 for b in EVEN)


@figure("p1-04-lab-bags-steps", size=(FULL, 2.7), aspect="auto", panels=2, share=False, kind="graph",
        alt="Two simulated runs. The upright axis is the mass of the coins in grams, from 0 to 50, with thin lines at each "
            "step. On the left five bags A to E stand on steps of 7.52 grams: the fifth, second, sixth, third and third "
            "step. On the right three bags stand on steps of 15.04 grams: the second, first and third step. Every point "
            "lies on a step in both pictures.")
def steps(left, right):
    for c, bags, unit, names, colour in ((left, FIVE, UNIT, "ABCDE", NEG), (right, EVEN, PAIR, "FGH", POS)):
        pl.plot_frame(c, 0.3, len(bags) + 0.9, 0, 50, x="", y="", xticks=(), yticks=(0, 10, 20, 30, 40, 50), grid=False)
        for k in range(1, int(50 / unit) + 1):
            c.segment((0.3, k * unit), (len(bags) + 0.6, k * unit), color=colour, width=0.6)
            c.text((len(bags) + 0.62, k * unit), str(k), pos="right", gap=2, color=colour)
        for i, b in enumerate(bags):
            c.point((i + 1, b[3]), color="ink", r=2.6)
            c.text((i + 1, 0), names[i], pos="below", gap=4)
    left.caption = "steps of 7.52 g"
    right.caption = "steps of 15.04 g"

"""S1, Chapter 9, fig:grn-problem-in-a-row. Problem: sand, a rock and pebbles in the wrong order."""

import random

from _s1 import CM, Art, card, page, thing
from _s1_09 import heap, pebble

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-problem-in-a-row", size=(FULL, 1.9), kind="drawing",
        alt="Three cards in the wrong order. A heap of sand, then one big rock, then a heap of round pebbles.")
def problem_in_a_row(c):
    page(c, FULL, 1.9)
    for k, what in enumerate(("sand", "rock", "pebbles")):
        x0 = 0.05 + 4.53 * k
        card(c, x0, 0.05, x0 + 4.3, CM * 1.9 - 0.05, what)
        x = x0 + 2.15
        if what == "sand":
            heap(Art(c, (x, 1.5)), "sand", 1.55)
        elif what == "rock":
            thing(Art(c, (x, 1.25), 1.55), "stone", "stone")
        else:
            rng = random.Random(4)
            for row, n in enumerate((5, 4, 2)):
                for i in range(n):
                    pebble(Art(c), (x + 0.68 * (i - (n - 1) / 2) + rng.uniform(-0.04, 0.04), 1.55 + 0.52 * row), 0.4, seed=row * 7 + i, fill=("#B4AFA8", "#9C968D", "#C9C2B6")[(i + row) % 3])

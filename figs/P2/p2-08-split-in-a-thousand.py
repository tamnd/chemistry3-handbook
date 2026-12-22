"""P2, Chapter 8, fig:pro-split-in-a-thousand. How many of 1,000 molecules of ethanoic acid are split at the concentrations of the table."""

import random

from _p2_08 import PROTON, part_split, ph, weak_h

from chb.figlib import FULL, figure

COLS, ROWS, D = 40, 25, 0.158
CASES = ((0.83, "0.83", 5), (0.10, "0.10", 13), (0.0010, "0.0010", 123))
assert [round(1000 * part_split(x)) for x, _, _ in CASES] == [5, 13, 123]
assert [round(ph(weak_h(x)), 2) for x, _, _ in CASES] == [2.42, 2.88, 3.91]


@figure("p2-08-split-in-a-thousand", size=(FULL, 1.75), kind="particles",
        alt="Three fields with 1,000 dots each, one dot for each molecule of ethanoic acid. The split ones are coloured. With 0.83 moles in a "
            "litre there are 5, with 0.10 there are 13, and with 0.0010 there are 123.")
def split_in_a_thousand(c):
    for k, (_, name, n) in enumerate(CASES):
        x0 = 7.15 * k
        split = set(random.Random(8 + k).sample(range(COLS * ROWS), n))
        for i in range(COLS * ROWS):
            p = (x0 + D * (i % COLS + 0.5), 1.4 + D * (i // COLS + 0.5))
            if i in split:
                c.circle(p, 0.075, n=16, color=None, fill=PROTON)
            else:
                c.circle(p, 0.045, n=10, color=None, fill="#B9BFC8")
        c.text((x0 + COLS * D / 2, 6.0), f"{name} mol/L", pos="center")
        c.text((x0 + COLS * D / 2, 0.6), f"{n} of 1,000 split", pos="center")

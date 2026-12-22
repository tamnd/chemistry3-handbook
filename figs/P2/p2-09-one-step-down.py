"""P2, Chapter 9, fig:buf-one-step-down. How much of the base partner one whole step of the pH uses up."""

import math

from _p2_09 import partner

from chb.figlib import FULL, figure

CASES = ((11, 11, "at the start"), (15, 7, "a third of a step lower"), (20, 2, "one step lower"))
assert [round(math.log10(b / a), 2) for a, b, _ in CASES] == [0.0, -0.33, -1.0]
assert round(9 / 11, 2) == 0.82
D = 0.92


@figure("p2-09-one-step-down", size=(FULL, 2.0), kind="particles",
        alt="Three fields with 22 particles each. At the start 11 of the acid and 11 of the base. A third of a step lower there are 15 and 7. One "
            "whole step lower there are 20 and 2. The particles that have changed have a coloured edge.")
def one_step_down(c):
    for k, (acids, bases, words) in enumerate(CASES):
        x0 = 6.7 * k
        for m in range(22):                            # column by column, from the left: the acid first
            at = (x0 + D * (m % 6 + 0.5) if m < 18 else x0 + D * (m % 6 + 1.5), 4.0 - D * (m // 6))
            partner(c, at, "HA" if m < acids else "A-", r=0.27, new=11 <= m < acids)
        c.label((x0 + 3 * D, 0.35), f"{acids}\\ \\mathrm{{HA}},\\quad {bases}\\ \\mathrm{{A^-}}", pos="center")
        c.text((x0 + 3 * D, 5.0), words, pos="center")
        if k < 2:
            c.arrow((x0 + 6 * D + 0.25, 2.6), (x0 + 6.7 - 0.25, 2.6), width=1.0, color="accent")
    c.view(-0.1, 19.1, 0.0, 5.3)

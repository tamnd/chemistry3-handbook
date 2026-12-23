"""F3, Chapter 6, fig:prp-both-ends. How long the solution lasts, with each input moved down and up. Moving: both-ends."""

from _f3_06 import BEST, BOTTLE, ENDS, LEFT, MEAN, READ, RIGHT, SPREAD, block

from chb.figlib import FULL, figure

NAMES = {"energy": r"energy, 80 ± 10 kJ/mol", "temperature": "refrigerator, 5 ± 2 °C", "days": "time at 25 °C, 30 ± 2 d"}
assert set(NAMES) == set(BOTTLE)
K = 0.034


@figure("f3-06-both-ends", size=(FULL * 0.95, 2.2), kind="graph",
        alt="Bars that start at 305 days. The energy reaches from 229 to 408 days, the refrigerator from 239 to 392, the time at 25 degrees from 285 to 326. All "
            "together reach from 202 to 442 days. Each bar is longer on the right side than on the left.")
def both_ends(c):
    def x(v):
        return K * (v - 180)
    rows = [(NAMES[k], *ENDS[k], READ) for k in NAMES] + [("all three together", BEST - LEFT, BEST + RIGHT, SPREAD)]
    for i, (name, a, b, colour) in enumerate(rows):
        y = -0.8 * i - (0.2 if i == 3 else 0)
        c.text((x(172), y), name, pos="left", gap=0)
        block(c, x(a), y - 0.27, x(b) - x(a), 0.54, colour)
        c.text((x(a) - 0.12, y), f"{a:.0f}", pos="left", gap=0, color=colour)
        c.text((x(b) + 0.12, y), f"{b:.0f}", pos="right", gap=0, color=colour)
    c.segment((x(BEST), 0.45), (x(BEST), -3.05), color=MEAN, width=1.2)
    c.text((x(BEST), 0.75), "305 days", color=MEAN)

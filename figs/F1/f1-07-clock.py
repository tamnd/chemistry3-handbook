"""F1, Chapter 7, fig:req-clock. Three beginnings of the clock of 1905, and the first reading at 15 minutes for each of them."""

import math

from _f1_07 import B, C, FIELD, middle, top
from _f1_07_rod import READINGS

from chb.figlib import FULL, figure, tint


def total(fast, shift):
    p, q = math.log(2) / 630, math.log(2) / fast
    peak = middle(top(p, q), p, q)
    return sum((y - middle(t + shift, p, q) / peak) ** 2 for t, y in READINGS)


ROWS = ((0, 5, FIELD), (-5, 0, B), (-10, -5, C))            # start of the clock after the removal, shift, colour
BEST = [min(range(40, 80), key=lambda h: total(h, s)) for _, s, _ in ROWS]
assert BEST == [65, 57, 49] and all(start - s == -5 for start, s, _ in ROWS)
W = 0.44


@figure("f1-07-clock", size=(FULL, 2.6), kind="drawing",
        alt="A line of time from 10 minutes before the rod comes out to 15 minutes after. The rod is in the gas for the first ten minutes, with the middle at minus 5. "
            "Three arrows of 15 minutes start when the rod comes out, in the middle, and when it goes in. The best half-lives are 65, 57 and 49 minutes.")
def clock(c):
    at = lambda t: (t + 10) * W
    c.polygon([(at(-10), 0), (at(0), 0), (at(0), 5.1), (at(-10), 5.1)], fill=tint("#5B6470", 0.86), color="none", width=0)
    c.text((at(-5), 5.5), "rod in the gas", pos="center")
    c.text((at(8), 5.5), "rod in the clean vessel", pos="center")
    c.segment((at(-5), 0), (at(-5), 5.1), color="muted", width=1.0, dash="dashed")
    c.segment((at(-10), 0), (at(16.5), 0), width=1.1)
    for t in (-10, -5, 0, 5, 10, 15):
        c.segment((at(t), 0), (at(t), -0.18), width=0.8)
        c.label((at(t), -0.2), str(t), pos="below", gap=1.5, size="footnotesize")
    for i, (start, s, colour) in enumerate(ROWS):
        y = 4.1 - 1.45 * i
        c.points([(at(start), y)], color=colour, r=3.2)
        c.arrow((at(start), y), (at(start + 15), y), color=colour, width=1.8)
        c.text((at(start + 7.5), y + 0.12), "15 min", pos="above", gap=0, size="small", color=colour)
        c.label((12.6, y), ("t + 5", "t", "t - 5")[i], pos="center")
        c.text((15.6, y), f"{BEST[i]} min", pos="left", gap=0, color=colour)
    c.text((12.6, 5.5), "age", pos="center")
    c.text((15.6, 5.5), "best fit", pos="center")
    c.text((at(17), -0.1), "min", pos="right", gap=0)
    c.view(-0.3, 17.2, -0.9, 5.9)

"""F1, Chapter 10, fig:wav-one-turn. The frequency axis of the record, rolled up to a ring."""

import math

import numpy as np

from _f1_10 import CH2, CH3, FIRST, SECOND, STEP, SUM, TURN

from chb.figlib import WIDE, figure

ROUND = 1 / STEP
assert round(ROUND) == 4808 and round(5000 - ROUND) == 192 and round(ROUND / 2) == 2404


def at(nu, r):
    a = TURN * nu / ROUND
    return (r * math.cos(a), r * math.sin(a))


@figure("f1-10-one-turn", size=(WIDE, 3.2), kind="drawing",
        alt="A ring with marks for the frequencies. Zero is on the right, plus 1000 and plus 2000 Hz go up and around against the clock, minus 1000 and "
            "minus 2000 Hz go down and around, and the ends of the window meet at the left. The groups of ethanol are in the lower half. A spiral "
            "starts at zero, makes a full round and ends a little above zero at 192 Hz.")
def one_turn(c):
    c.circle((0, 0), 3.0, color="ink", width=1.3)
    for nu in (0, 1000, 2000, -1000, -2000):
        c.segment(at(nu, 2.88), at(nu, 3.12), width=1.0)
        c.text(at(nu, 2.4 if abs(nu) < 2000 else 2.05), f"{nu:+,}".replace("-", "−") if nu else "0", pos="center", gap=0)
    c.segment(at(ROUND / 2, 2.75), at(ROUND / 2, 3.25), width=1.4)
    c.text(at(ROUND / 2, 3.85), "±2,404 Hz", pos="left", gap=3)
    c.text((0, 0.3), "one round:", pos="center", gap=0)
    c.text((0, -0.3), "4,808 Hz", pos="center", gap=0)
    for nu, words, colour, pos in ((CH2, "−422 Hz", SECOND, "right"), (CH3, "−1,410 Hz", FIRST, "below")):
        c.point(at(nu, 3.0), color=colour, r=4)
        c.text(at(nu, 4.35), words, pos=pos, gap=4, color=colour)
        c.segment(at(nu, 3.15), at(nu, 4.35), color=colour, width=0.7)
    s = np.linspace(0, 1, 200)
    c.path([at(5000 * u, 3.35 + 0.75 * u) for u in s], color=SUM, width=1.4, arrow="->")
    c.path([at(192.3, 4.1), at(192.3, 3.1)], color=SUM, width=0.7, dash="dashed")
    c.text(at(192.3, 4.15), "5,000 Hz appears at 192 Hz", pos="right", gap=5, color=SUM)
    c.view(-6.4, 9.0, -5.1, 4.3)

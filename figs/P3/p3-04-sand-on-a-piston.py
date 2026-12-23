"""P3, Chapter 4, fig:one-sand-on-a-piston. A gas goes from 2 bar to 1 bar: in one jump, and grain by grain."""

import random

from _p3_04 import BIG, GREY, HIGH, LOW, SAND, STOCK, cylinder, page, say, tint

from chb.figlib import FULL, figure

H = 2.75
UNIT = 1.15 / LOW                                                     # cm for one litre
W, WALL = 1.55, 4.1


def heap(c, x, y, n, seed=3):
    """n grains of sand on the piston, in rows. 39 grains are the weight of 1 bar."""
    rnd = random.Random(seed)
    per = 13
    for k in range(n):
        row, i = divmod(k, per)
        c.circle((x + (i - (per - 1) / 2) * 0.112 + rnd.uniform(-0.02, 0.02), y + 0.06 + row * 0.115), 0.055, color=None, fill=tint(SAND, 0.15 + 0.25 * (k % 3) / 2))


def block(c, x, y):
    c.polygon([(x - 0.5, y), (x + 0.5, y), (x + 0.5, y + 0.42), (x - 0.5, y + 0.42)], fill=tint(STOCK, 0.6), color=STOCK, width=0.9)


@figure("p3-04-sand-on-a-piston", size=(FULL, H), kind="apparatus",
        alt="(a) A cylinder with two weights on its piston. One weight is pushed aside, and the piston jumps to twice the height. (b) Four cylinders in a row. The "
            "heap of sand on the piston gets smaller from one to the next, and the piston rises a little each time, up to the same height as in (a).")
def sand(c):
    page(c, FULL, H)
    y = 0.95
    say(c, 0.0, 6.5, "(a) one jump", pos="right", gap=0)
    say(c, 5.5, 6.5, "(b) grain by grain", pos="right", gap=0)
    for x, v, n in ((0.95, LOW, 2), (3.55, HIGH, 1)):
        top = cylinder(c, x, y, W, WALL, v * UNIT)
        for k in range(n):
            block(c, x, top + 0.42 * k)
    c.arrow((1.9, 2.9), (2.6, 2.9), width=1.8)
    c.segment((4.95, 0.75), (4.95, 6.6), color=GREY, width=0.5, dash="dashed")
    states = (2.0, 1.6, 1.25, 1.0)
    for k, p in enumerate(states):
        x = 6.35 + k * 2.1
        v = LOW * 2 / p
        top = cylinder(c, x, y, W, WALL, v * UNIT)
        heap(c, x, top, round(39 * p))
        say(c, x, y, f"${p:g}$ bar", "mutedtext", "below", gap=4)
        if k:
            c.arrow((x - 1.24, 2.9), (x - 0.86, 2.9), width=0.9, color=GREY)
    for x, p in ((0.95, 2), (3.55, 1)):
        say(c, x, y, f"${p}$ bar", "mutedtext", "below", gap=4)
    assert abs(HIGH / LOW - 2) < 1e-9 and 6.35 + 3 * 2.1 + W / 2 < BIG

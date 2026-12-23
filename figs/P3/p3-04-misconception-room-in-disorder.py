"""P3, Chapter 4, fig:one-misconception-room-in-disorder. The mess on a desk against its warmth."""

import random

from _p3_04 import ENTROPY, GREY, HEAT, STOCK, page, say, thermometer, tint

from chb.figlib import FULL, figure

H = 2.4
WOOD, WARMER = 20 * 1500, 0.01
assert abs(WOOD * WARMER / 300 - 1) < 1e-12                          # J/K, at 300 K


def desk(c, x, y):
    c.polygon([(x - 2.1, y), (x + 2.1, y), (x + 2.1, y + 0.22), (x - 2.1, y + 0.22)], fill=tint("#A16207", 0.4), color=STOCK, width=1.0)
    for s in (-1, 1):
        c.polygon([(x + s * 1.9 - 0.1, y - 1.6), (x + s * 1.9 + 0.1, y - 1.6), (x + s * 1.9 + 0.1, y), (x + s * 1.9 - 0.1, y)], fill=tint("#A16207", 0.4), color=STOCK, width=1.0)


@figure("p3-04-misconception-room-in-disorder", size=(FULL, H), kind="drawing",
        alt="Left: a desk with papers and pencils in a heap; the mess counts for 10 to the minus 21 joules per kelvin. Right: the same desk, tidy, with a thermometer that rises by a hundredth of a kelvin; this "
            "counts for 1 joule per kelvin.")
def mess(c):
    page(c, FULL, H)
    rnd = random.Random(3)
    for x in (3.2, 10.2):
        desk(c, x, 3.05)
    for k in range(9):
        x, y, a = 3.2 + rnd.uniform(-1.3, 1.3), 3.42 + 0.1 * (k // 2), rnd.uniform(-0.35, 0.35)
        c.polygon([(x - 0.42, y - 0.42 * a), (x + 0.42, y + 0.42 * a), (x + 0.42, y + 0.42 * a + 0.1), (x - 0.42, y - 0.42 * a + 0.1)], fill="white", color=GREY, width=0.7)
    for x, y, dx, dy in ((2.1, 3.35, 0.7, 0.75), (4.2, 3.35, -0.35, 0.9), (4.5, 3.33, 0.5, 0.1)):
        c.segment((x, y), (x + dx, y + dy), color="#B45309", width=1.8)
    for k in range(9):
        c.polygon([(8.6, 3.31 + 0.1 * k), (9.45, 3.31 + 0.1 * k), (9.45, 3.40 + 0.1 * k), (8.6, 3.40 + 0.1 * k)], fill="white", color=GREY, width=0.5)
    for k in range(3):
        c.segment((9.9, 3.36 + 0.13 * k), (10.75, 3.36 + 0.13 * k), color="#B45309", width=1.8)
    thermometer(c, 11.75, 3.45, 1.95, 0.55)
    c.arrow((12.15, 4.15), (12.15, 4.85), color=HEAT, width=1.3)
    say(c, 11.45, 4.90, "+0.01 K", HEAT, "left", gap=0)
    say(c, 3.2, 5.6, "the mess")
    say(c, 10.2, 5.6, "the warmth")
    say(c, 3.2, 0.95, "$10^{-21}$ J/K", ENTROPY, size="large")
    say(c, 10.2, 0.95, "$1$ J/K", ENTROPY, size="large")
    say(c, 3.2, 0.32, "far below every thermometer", "mutedtext")
    say(c, 10.2, 0.32, "for 20 kg of wood and paper", "mutedtext")
    c.segment((6.7, 0.4), (6.7, 5.9), color="mutedtext", width=0.4, dash="dashed")

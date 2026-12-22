"""P1, Chapter 13, fig:gas-summary. A gas, pressed and heated, in three views."""

import math

import numpy as np
from _p1_13 import AIR, PUSH, syringe

from chb.figlib import FULL, figure

N, SIZE, HIGH = 9, 0.27, 4.0
# mL, K, kPa, hits in a second, push of a hit (both beside the first row), the words, the height of the row
ROWS = ((10, 300, 100, 1, 1, "at the start", 14.6), (5, 300, 200, 2, 1, "pressed", 7.3),
        (10, 600, 200, math.sqrt(2), math.sqrt(2), "heated, held in place", 0.0))
for ml, T, p, often, hard, *_ in ROWS:
    assert math.isclose(p * ml / T, 100 * 10 / 300) and math.isclose(often * hard, p / 100)
    assert math.isclose(often, math.sqrt(T / 300) * 10 / ml) and math.isclose(hard, math.sqrt(T / 300))


def crowd():
    """Places and ways of flight: apart in half the box, and no arrow leaves the box in any row."""
    rng, out, inside = np.random.default_rng(31), [], lambda v, high: 0.12 < v < high - 0.12
    while len(out) < N:
        u, v, way = *rng.uniform((0.06, 0.1), (0.94, 0.9)), rng.uniform(0, 2 * math.pi)
        ends = [(0.35 + u * (0.72 * ml - 0.7) + 0.95 * hard * math.cos(way), v * HIGH + 0.95 * hard * math.sin(way), 0.72 * ml)
                for ml, _, _, _, hard, *_ in ROWS]
        if (all(inside(x, long) and inside(y, HIGH) for x, y, long in ends)
                and all(math.hypot((u - q[0]) * 2.9, (v - q[1]) * HIGH) > 0.95 for q in out)):
            out.append((u, v, way))
    return out


CROWD = crowd()


@figure("p1-13-summary-three-views", size=(FULL, 3.5), kind="three-views",
        alt="Three rows of three pictures. A closed syringe with 10 mL of air at 300 K; nine balls with arrows in a box; "
            "100 kPa, one times the hits and one times the push. Pressed to 5 mL: the same balls and arrows in half the box; "
            "200 kPa, twice the hits, the same push. Heated to 600 K at 10 mL: the full box with longer arrows; 200 kPa, "
            "1.41 times the hits and 1.41 times the push.")
def summary_three_views(c):
    for x, words in ((4.6, "what you see"), (16.4, "what the particles do"), (27.6, "what the symbols say")):
        c.text((x, 20.4), words)
    for ml, T, p, often, hard, words, y in ROWS:
        syringe(c, 0.4, y + 2.6, ml)
        c.rounded_rect(-0.75, y + 2.05, -0.1, y + 3.15, 0.15, fill="light", width=0.8)
        c.text((2.6, y + 0.1), f"{words}, {T} K", size="footnotesize", pos="center")
        x0, long = 13.0, 0.72 * ml
        c.path([(x0 + 8.4, y + 0.6 + HIGH), (x0, y + 0.6 + HIGH), (x0, y + 0.6), (x0 + 8.4, y + 0.6)], width=1.0)
        c.polygon([(x0 + long, y + 0.6), (x0 + long + 0.45, y + 0.6), (x0 + long + 0.45, y + 0.6 + HIGH),
                   (x0 + long, y + 0.6 + HIGH)], fill="light", width=0.9)
        for u, v, way in CROWD:
            q = (x0 + 0.35 + u * (long - 0.7), y + 0.6 + v * HIGH)
            s = 0.95 * hard
            c.arrow(q, (q[0] + s * math.cos(way), q[1] + s * math.sin(way)), color=PUSH, width=1.1)
            c.circle(q, SIZE, color=AIR, fill=AIR)
        c.label((27.6, y + 4.3), rf"pV = {p}\ \mathrm{{kPa}} \times {ml}\ \mathrm{{mL}}", pos="center")
        times = lambda z: rf"\times {z:.2f}" if z != int(z) else rf"\times {int(z)}"
        c.label((27.6, y + 2.7), rf"\mathrm{{hits}}\ {times(often)},\ \ \mathrm{{push}}\ {times(hard)}", pos="center")
        c.label((27.6, y + 1.1), rf"p\ {times(p / 100)}", pos="center")

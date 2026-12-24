"""F6, Chapter 8, fig:smo-heaps. One crop of crystals, sorted into two heaps, and what the solution of each heap does to the light."""

import random

from _f6_08 import FULL, GREY, HANDS, INK, SOURCE, arrow, canvas, card, crystal, figure, math, say

rnd = random.Random(8)


def heap(c, x, y, hands, w=1.5):
    """Small crystals that lie side by side in rows."""
    for k, m in enumerate(hands):
        crystal(c, x - w + (k % 4) * 2 * w / 3 + 0.12 * rnd.uniform(-1, 1), y + 0.95 * (k // 4) + 0.08 * rnd.uniform(-1, 1), m, 0.24, rnd.uniform(-35, 35), 0.5)


def dial(c, x, y, sign, r=0.62):
    """The plane of the light as an eye sees it: before (dashed) and after the tube."""
    c.circle((x, y), r, n=60, color=GREY, fill="white", width=0.9)
    c.segment((x, y - 0.85 * r), (x, y + 0.85 * r), color=GREY, width=1.0, dash="dashed")
    if sign:
        a = math.radians(sign * 24)
        u, v = 0.85 * r * math.sin(a), 0.85 * r * math.cos(a)
        c.segment((x - u, y - v), (x + u, y + v), color=SOURCE, width=2.0)
        arc = [(x + 1.12 * r * math.sin(t * a), y + 1.12 * r * math.cos(t * a)) for t in (0, 0.25, 0.5, 0.75, 1)]
        c.path(arc, color=SOURCE, width=1.2, arrow="->")
    else:
        c.segment((x, y - 0.85 * r), (x, y + 0.85 * r), color=SOURCE, width=2.0)


MIXED = [1, -1, -1, 1, -1, 1, 1, -1, 1, 1, -1, -1]
assert MIXED.count(1) == MIXED.count(-1)


@figure("f6-08-two-heaps", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="At the left lies one crop with crystals of both forms. Its solution does not turn the light. Two arrows lead to two heaps, one with the right crystals and one with the left ones. The solution of the right heap turns the plane of light to the right, that of the left heap to the left.")
def sorting(c):
    canvas(c, FULL, 2.25)
    card(c, 0.05, 1.3, 4.25, 4.5, GREY, 0.97)
    say(c, 2.15, 4.85, "one crop")
    heap(c, 2.15, 1.95, MIXED)
    say(c, 2.15, 0.85, ["solution of both together:", "the light is not turned"], color=GREY)
    for y0, m, words in ((2.95, 1, "to the right"), (0.05, -1, "to the left")):
        card(c, 6.1, y0, 10.0, y0 + 2.35, HANDS[m], 0.95)
        heap(c, 8.05, y0 + 0.65, [m] * MIXED.count(m), 1.4)
        arrow(c, (4.4, 2.9), (6.0, y0 + 1.2), INK)
        arrow(c, (10.1, y0 + 1.2), (10.75, y0 + 1.2), INK)
        dial(c, 11.7, y0 + 1.45, m)
        say(c, 11.7, y0 + 0.4, words, color=SOURCE)
    say(c, 5.0, 5.1, ["sorted", "by hand"], color=GREY)

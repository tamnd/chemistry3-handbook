"""S14, Chapter 8, fig:met-hot-end-shakes. Two ways of heat: shaking from neighbour to neighbour, and electrons that run far."""

import numpy as np
from _s14_08 import FILL, IRON, MARK, MINUS, POOL, STRUT, ball, core, electron, page, tint

from chb.figlib import FULL, figure

HOT, COLD = "#DC2626", "#2563EB"


def shake(c, p, r, size):
    """Two arcs on each side of a ball, as large as the shaking."""
    for s in (0, 180):
        for k in (1, 2):
            c.arc(p, r + 0.09 * k * size + 0.03, s - 38, s + 38, color=MARK, width=0.4 + 1.0 * size)


@figure("s14-08-hot-end-shakes", size=(FULL, 2.5), kind="particles",
        alt="Two rods, hot at the left end. In the upper one nine balls shake, with large arcs on the left and none on the right. In the lower one the cores shake too, and blue electrons "
            "make long jumps over several cores to the right.")
def hot_end_shakes(c):
    page(c, FULL, 2.5)
    size = [max(0.0, 1.0 - k / 6) for k in range(9)]
    for y, metal in ((4.75, False), (1.85, True)):
        high = 0.55 if not metal else 1.0
        c.polygon([(0.25, y - high), (0.55, y - high), (0.55, y + high), (0.25, y + high)], fill=HOT, color=None)
        if metal:
            c.rounded_rect(0.6, y - high, 13.2, y + high, 0.15, fill=POOL, color=None, layer=FILL)
        for k in range(9):
            p, s = (1.35 + 1.4 * k, y), size[k] if not metal else max(0.25, 1.0 - k / 11)
            if metal:
                core(c, p, r=0.27)
            else:
                ball(c, p, 0.33, IRON)
            if s > 0:
                shake(c, p, 0.27 if metal else 0.33, s)
        if metal:
            for x, dy, far in ((1.0, 0.68, 4.6), (2.9, -0.68, 5.2), (6.6, 0.68, 4.8), (9.4, -0.68, 3.2)):
                c.arrow((x + 0.15, y + dy), (x + far, y + dy), color=MINUS, width=1.5)
                electron(c, x, y + dy, 0.12)
    c.text((0.3, 6.0), STRUT + "only shaking: each one knocks on the next", pos="right", gap=0)
    c.text((0.3, 3.3), STRUT + "a metal: shaking, and electrons that run far", pos="right", gap=0)
    c.text((0.3, 0.38), STRUT + "hot end", pos="right", gap=0, color=HOT)
    c.text((13.2, 0.38), STRUT + "cold end", pos="left", gap=0, color=COLD)

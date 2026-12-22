"""F2, Chapter 7, fig:cry-lab-steps. The four steps of the home lab with sand, salt and paper clips."""

import math

from _f2_07 import DEEP, PAPER, PUSH, SAND, STEEL, WATER, bed, beaker, clip, dots, funnel, tint

from chb.figlib import FULL, figure

R, TOP = 4.6, 3.3                                           # the bowl: its radius and its height


def bowl(c, level, sand, salt=0):
    """A plastic bowl with a bed of sand, with grains of salt in it or with water over it."""
    def half(y):
        return math.sqrt(R * R - (R - y) ** 2)

    def pool(h):
        n = 14
        side = [(half(h * k / n), h * k / n) for k in range(n + 1)]
        return [(-x, y) for x, y in reversed(side)] + side
    if level:
        c.path(pool(level), closed=True, color=None, fill=DEEP)
        c.segment((-half(level), level), (half(level), level), color=WATER, width=0.8)
    c.path(pool(sand), closed=True, color=None, fill=tint(SAND, 0.7))
    dots(c, lambda x, y: y < sand - 0.1 and abs(x) < half(y) - 0.15, (-R, R, 0.1, sand), 90, 0.11, 3)
    if salt:
        dots(c, lambda x, y: y < sand - 0.1 and abs(x) < half(y) - 0.15, (-R, R, 0.1, sand), salt, 0.14, 5, WATER)
    c.path(pool(TOP), width=1.6)


@figure("f2-07-lab-three-parts-steps", size=(FULL, 2.2), panels=4, cols=4, kind="apparatus",
        alt="Four pictures. A flat magnet in a sheet of paper over a bowl of sand and salt, with four paper clips hanging on it. The bowl with water over the sand and a spoon in it. A funnel with a "
            "paper filter in a cup, with sand in the paper and clear water below. A wide flat plate with a thin layer of water under a roof of paper, with arrows that rise from the water.")
def steps(a, b, c, d):
    for k in (a, b, c, d):
        k.view(-5.2, 5.2, -0.6, 11.2)
        k.segment((-5.0, -0.12), (5.0, -0.12), color=STEEL, width=2.4)
    bowl(a, 0, 1.7, 45)
    a.path([(-2.9, 8.5), (2.9, 8.5), (2.9, 7.0), (-2.9, 7.0)], closed=True, fill="white", color=PAPER, width=1.0)
    a.rounded_rect(-2.5, 7.25, 2.5, 8.25, 0.15, fill=tint(PUSH, 0.35), width=1.0)
    a.text((0, 7.75), "magnet", gap=0, size="small")
    for x, t in ((-2.0, 8), (-0.7, -10), (0.6, 5), (1.9, -6)):
        clip(a, (x, 5.75), 0.85, t)
    a.arrow((4.2, 5.2), (4.2, 8.6), color=PUSH, width=1.4)
    bowl(b, 2.7, 1.1)
    b.segment((0.4, 1.3), (3.6, 7.6), color=STEEL, width=3.0)
    b.text((0, 9.4), "50 mL", gap=0, size="small", color=WATER)
    b.arrow((-1.2, 8.8), (-1.2, 4.2), color=WATER, width=1.6)
    beaker(c, (0, 0), 6.6, 5.2, 1.7)
    bed(c, (0, 4.7), 1.9, n=110)
    funnel(c, (0, 4.7), side=6.0, stem=2.3, paper=5.0)
    for y in (1.95, 2.3):
        c.circle((0.1, y), 0.12, fill=WATER, color=None)
    c.text((0, 10.7), "2 times 15 mL", gap=0, size="small", color=WATER)
    d.path([(-4.35, 0.42), (-4.1, 0.08), (4.1, 0.08), (4.35, 0.42)], closed=True, color=None, fill=DEEP)
    d.path([(-4.8, 1.0), (-4.1, 0.05), (4.1, 0.05), (4.8, 1.0)], width=1.4)
    d.path([(-4.9, 5.0), (0, 6.6), (4.9, 5.0)], color=PAPER, width=1.6)
    for s in (-1, 1):
        d.segment((4.9 * s, 5.0), (4.9 * s, 0), color="light", width=1.2)
        d.arrow((2.4 * s, 1.4), (3.9 * s, 4.3), color=WATER, width=1.4)
    d.arrow((0, 1.4), (0, 4.6), color=WATER, width=1.4)
    d.text((0, 9.4), "some days", gap=0, size="small")

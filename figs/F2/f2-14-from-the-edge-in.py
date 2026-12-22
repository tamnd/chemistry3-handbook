"""F2, Chapter 14, fig:emg-edge-in. A puddle from above, wiped from the middle outwards, and taken up inside a ring of pads."""

import math

from _f2_14 import BAD, GOOD, SPILL, blob, tint, words

from chb.figlib import FULL, figure


def pad(c, x, y, a, w=1.0, h=0.5, colour=GOOD):
    t = math.radians(a)

    def p(u, v):
        return (x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t))
    c.polygon([p(-w / 2, -h / 2), p(w / 2, -h / 2), p(w / 2, h / 2), p(-w / 2, h / 2)], fill=tint(colour, 0.7), color=colour, width=1.0)
    c.segment(p(-0.35 * w, 0), p(0.35 * w, 0), color=colour, width=0.6)


@figure("f2-14-from-the-edge-in", size=(FULL, 2.05), kind="drawing",
        alt="Two puddles from above. On the left, from the middle: a pad starts in the middle, four arrows point outwards, and the puddle has grown beyond its old edge, which is a dashed line. On the right, from the edge: ten pads lie in a closed ring around the puddle, and arrows point from the ring to the middle. The puddle has kept its size.")
def edge(c):
    c.view(0, 13.4, 0, 5.18)
    y = 3.0
    x = 3.4
    blob(c, x, y, 2.75, 1.85, k=0.75)
    c.path([(x + 1.75 * math.cos(i * math.pi / 36), y + 1.15 * math.sin(i * math.pi / 36)) for i in range(72)], closed=True, color=SPILL, width=1.2, dash="dashed")
    pad(c, x, y, 0, 1.1, 0.7, BAD)
    for a in (35, 145, 215, 325):
        t = math.radians(a)
        c.path([(x + 0.8 * math.cos(t), y + 0.6 * math.sin(t)), (x + 2.3 * math.cos(t), y + 1.55 * math.sin(t))], color=BAD, width=1.8, arrow="->")
    words(c, x, 0.62, "From the middle: the puddle grows.", color=BAD)
    words(c, x, 0.22, "dashed: its first edge", size="scriptsize", color="mutedtext")
    x = 10.0
    blob(c, x, y, 1.68, 1.1, k=0.55)
    n = 10
    ring = [2 * math.pi * k / 3600 for k in range(3601)]
    way = [0.0]
    for s, t in zip(ring, ring[1:]):
        way.append(way[-1] + math.hypot(2.1 * (math.cos(t) - math.cos(s)), 1.5 * (math.sin(t) - math.sin(s))))
    for i in range(n):
        t = next(a for a, w in zip(ring, way) if w >= way[-1] * i / n)
        u, v = 2.1 * math.cos(t), 1.5 * math.sin(t)
        pad(c, x + u, y + v, math.degrees(math.atan2(1.5 * math.cos(t), -2.1 * math.sin(t))), 1.34, 0.46)
    for a in (35, 145, 215, 325):
        t = math.radians(a)
        c.path([(x + 1.6 * math.cos(t), y + 1.1 * math.sin(t)), (x + 0.55 * math.cos(t), y + 0.38 * math.sin(t))], color=GOOD, width=1.8, arrow="->")
    words(c, x, 0.62, "From the edge: it stays where it is.", color=GOOD)
    words(c, x, 0.22, "the ring comes first", size="scriptsize", color="mutedtext")

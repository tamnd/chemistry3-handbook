"""F2, Chapter 14, fig:emg-plan. A room of 9 m x 5 m from above, to scale, with the ways from one person to two doors, a phone and a tap. A step is 0.7 m."""

import math

from _f2_14 import CLOTH, GOOD, HOT, STEEL, WATER, WAY, WOOD, above, tint

from chb.figlib import FULL, figure

STEP = 0.7
HERE = (3.3, 2.5)
WAYS = {"door": [HERE, (3.3, 1.55), (7.6, 1.55), (7.95, 0.1)], "second door": [HERE, (0.75, 2.5), (0.75, 4.9)], "phone": [HERE, (3.3, 1.75), (8.65, 1.75)], "tap": [HERE, (6.75, 2.5), (6.75, 4.0)]}


def steps(way):
    return round(sum(math.dist(p, q) for p, q in zip(way, way[1:], strict=False)) / STEP)


COUNT = {k: steps(w) for k, w in WAYS.items()}
assert COUNT == {"door": 10, "second door": 7, "phone": 9, "tap": 7}, COUNT


@figure("f2-14-plan-with-four-ways", size=(FULL, 3.15), kind="drawing",
        alt="A room from above, 9 metres by 5 metres, with three benches. One person stands at the middle bench. Dashed lines lead from the person to a door at the lower right, 10 steps, to a second door at the upper left, 7 steps, to a phone on the right wall, 9 steps, and to a tap at the back wall, 7 steps. A bag lies on the floor on the way to the second door.")
def plan(c):
    s = 1.4
    c.view(-0.4, 13.0, -0.62, 7.34)

    def p(u, v):
        return (s * u, s * v)
    c.polygon([p(-0.13, -0.13), p(9.13, -0.13), p(9.13, 5.13), p(-0.13, 5.13)], fill=tint("ink", 0.55), color=None)
    c.polygon([p(0, 0), p(9, 0), p(9, 5), p(0, 5)], fill="white", color=None)
    # doors: an opening in the wall and a wing
    for x0, x1, y, side in ((7.55, 8.45, 0, -1), (0.3, 1.2, 5, 1)):
        c.polygon([p(x0, y), p(x1, y), p(x1, y + 0.13 * side), p(x0, y + 0.13 * side)], fill="white", color=None)
        c.segment(p(x0, y + 0.07 * side), p(x0 + 0.72, y + side * (0.07 + 0.3)) if side < 0 else p(x0 + 0.8, y + 0.07 * side), color=GOOD, width=2.4)
    # benches
    for x0, y0, x1, y1 in ((1.6, 2.95, 5.9, 3.65), (1.6, 0.45, 5.9, 1.1), (2.2, 4.4, 8.9, 4.98)):
        c.polygon([p(x0, y0), p(x1, y0), p(x1, y1), p(x0, y1)], fill=tint(WOOD, 0.7), color=WOOD, width=0.9)
    c.rounded_rect(*p(6.35, 4.47), *p(7.15, 4.9), 0.08, fill=tint(WATER, 0.7), color=STEEL, width=1.0)
    c.segment(p(6.75, 4.95), p(6.75, 4.68), color=STEEL, width=2.6)
    # glass things on the benches, from above
    for u, v, r, k in ((2.1, 3.3, 0.13, WATER), (2.6, 3.42, 0.09, STEEL), (3.6, 3.25, 0.15, "#C08A1E"), (4.6, 3.35, 0.12, WATER), (5.4, 3.2, 0.1, STEEL), (2.4, 0.8, 0.12, STEEL), (4.1, 0.75, 0.14, WATER), (5.2, 0.8, 0.1, STEEL),
                       (3.2, 4.7, 0.12, WATER), (4.9, 4.7, 0.13, STEEL)):
        c.circle(p(u, v), s * r, fill=tint(k, 0.65), color=k, width=0.8)
    # the phone on the right wall
    c.rounded_rect(*p(8.72, 1.5), *p(8.98, 2.0), 0.05, fill=HOT, color=None)
    # the bag that lies in the way
    c.rounded_rect(*p(0.52, 3.55), *p(0.98, 3.9), 0.1, fill=tint(CLOTH[1], 0.45), color=CLOTH[1], width=0.9)
    # the four ways
    for name, way in WAYS.items():
        c.path([p(*q) for q in way], color=WAY, width=1.4, dash="dashed", arrow="->")
    above(c, *p(*HERE), cloth=CLOTH[0], r=0.27)
    for name, (u, v) in {"door": (7.15, 0.95), "second door": (1.3, 2.18), "phone": (7.45, 2.08), "tap": (5.75, 2.2)}.items():
        c.text(p(u, v), r"\strut \textbf{" + str(COUNT[name]) + "} steps", gap=0, color=WAY)
    c.text(p(8.25, 0.38), r"\strut door", gap=0, color=GOOD, pos="right")
    c.text(p(1.32, 4.72), r"\strut second", pos="right", gap=0, color=GOOD, size="footnotesize")
    c.text(p(1.32, 4.46), r"\strut door{}", pos="right", gap=0, color=GOOD, size="footnotesize")
    c.text(p(8.62, 2.25), r"\strut phone", pos="center", gap=0, color=HOT)
    c.text(p(7.28, 4.7), r"\strut tap", pos="right", gap=0, color=WATER)

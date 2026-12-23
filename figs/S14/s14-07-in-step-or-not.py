"""S14, Chapter 7, fig:rng-in-step. The crystal on its table, and why a layer that is flat gives a strong ray."""

import math

from _s14 import MARK, page

from chb.figlib import FILL, FULL, figure, tint

STEEL, RAY, RING, LATE = "#6B7280", "#7C3AED", "#0F6868", "#B45309"
A = 28.0


def turned(p, angle, u, v):
    """The point that lies u along and v across a direction from p."""
    a = math.radians(angle)
    return p[0] + u * math.cos(a) - v * math.sin(a), p[1] + u * math.sin(a) + v * math.cos(a)


def layer(c, o, angle, v, up=0.0, wide=(-0.85, 0.0, 0.85), half=0.33, dot=0.06):
    """Flat or bent rings from the side: six atoms on one line, or in turn on two lines that are `up` apart."""
    for m in wide:
        q = [turned(o, angle, m + half * (k - 2.5) / 2.5, v + (up / 2 if k % 2 else -up / 2)) for k in range(6)]
        c.path(q, color=RING, width=1.2)
        for p in q:
            c.circle(p, dot, color=None, fill=RING)


@figure("s14-07-in-step-or-not", size=(FULL, 2.6), kind="apparatus",
        alt="Left, from above: an X-ray tube in a box of lead, a wall with a slit, a crystal on a turning table with a scale, and a chamber on an arm that takes up the reflected ray. "
            "In the crystal flat molecules lie in layers. Right, two layers enlarged: above, flat rings send back one ray in step. Below, bent rings stand on two levels and send back two rays that are "
            "not in step.")
def in_step(c):
    page(c, FULL, 2.6)
    o = (4.75, 2.5)
    c.circle(o, 1.5, color=STEEL, width=1.0, fill=tint(STEEL, 0.92), layer=FILL)
    for t in range(0, 360, 10):
        c.segment(turned(o, t, 1.5, 0), turned(o, t, 1.5 - (0.2 if t % 30 == 0 else 0.11), 0), color=STEEL, width=0.7)
    # tube in its box of lead, and the slit
    c.path([(0.2, 1.6), (1.95, 1.6), (1.95, 2.4), (1.75, 2.4), (1.75, 1.8), (0.4, 1.8), (0.4, 3.2), (1.75, 3.2), (1.75, 2.6), (1.95, 2.6), (1.95, 3.4), (0.2, 3.4)], closed=True,
           color="ink", width=0.7, fill="#6B7280")
    c.circle((1.05, 2.5), 0.45, color=STEEL, width=1.1, fill=tint("#0D9488", 0.9))
    for s in (-1, 1):
        c.path([(2.65, 2.5 + 0.06 * s), (2.8, 2.5 + 0.06 * s), (2.8, 2.5 + 0.75 * s), (2.65, 2.5 + 0.75 * s)], closed=True, color="ink", width=0.7, fill="#6B7280")
    # the crystal with its layers
    c.path([turned(o, A, u, v) for u, v in ((-0.95, 0.09), (0.95, 0.09), (0.95, -0.72), (-0.95, -0.72))], closed=True, color="#1D4ED8", width=1.0, fill=tint("#2563EB", 0.86))
    for v in (0.0, -0.21, -0.42, -0.63):
        layer(c, o, A, v, wide=(-0.62, 0.0, 0.62), half=0.24, dot=0.032)
    c.segment((1.3, 2.5), o, color=RAY, width=1.6)
    c.arrow(o, turned(o, 2 * A, 2.55, 0), color=RAY, width=1.6)
    c.path([turned(o, 2 * A, u, v) for u, v in ((2.2, 0.36), (4.1, 0.36), (4.1, -0.36), (2.2, -0.36))], closed=True, color="ink", width=1.0, fill=tint("#B45309", 0.75), layer=FILL)
    c.segment(turned(o, 2 * A, 1.5, 0.0), turned(o, 2 * A, 2.2, 0.0), color=STEEL, width=0.6)
    c.text((1.05, 1.1), r"\strut tube in lead", pos="center")
    c.text((2.72, 3.65), r"\strut slit", pos="center")
    c.text((4.75, 0.6), r"\strut crystal on a turning table", pos="center")
    c.text((5.35, 5.6), r"\strut chamber", pos="left")
    # the two enlargements
    b, x = 32.0, 10.9
    for y, up, words in ((4.35, 0.0, "flat rings: all in step"), (1.35, 0.36, "bent rings: two that differ")):
        c.rounded_rect(8.5, y - 0.75, 13.3, y + 1.75, 0.15, color=MARK, width=0.9, fill="white", layer=FILL)
        layer(c, (x, y), 0.0, 0.0, up=up, wide=(-1.45, 0.0, 1.45), half=0.55, dot=0.075)
        for k, v in enumerate((up / 2, -up / 2) if up else (0.0,)):
            colour = LATE if k else RAY
            p = (x, y + v)
            c.segment(turned(p, 180 - b, 1.75, 0), p, color=colour, width=1.5, dash="dashed" if k else "solid")
            c.arrow(p, turned(p, b, 1.75, 0), color=colour, width=1.5, dash="dashed" if k else "solid")
        c.text((x, y - 0.5), r"\strut " + words, pos="center", size="small")

"""S14, Chapter 11, fig:gia-lab-tape. A dark field, piece 0 on it, and piece 1 that splits print 0."""

import math

from _s14_11 import CARBON, LONE, STRUT, page, tint

from chb.figlib import FULL, figure

TAPE, EDGE = "#F3E7BE", "#C9A227"
TILT = math.radians(34)


def block(c, x0, y0, x1, y1, **style):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **style)


@figure("s14-11-lab-tape", size=(FULL, 2.2), kind="apparatus",
        alt="Three steps. 1, from above: a pencil fills a square of 1 cm on paper. 2, from above: the sticky end of piece 0 lies on the dark square, and its handle points to the right. "
            "3, from the side: piece 0 and piece 1 open like a book. Their handles are pulled apart, and each piece keeps some of the dark layers.")
def lab_tape(c):
    page(c, FULL, 2.2)
    # 1: the field, from above
    block(c, 0.2, 1.1, 3.4, 5.0, fill="white", color="ink", width=1.0)
    block(c, 1.05, 2.2, 2.05, 3.2, fill=CARBON, color=None)
    c.text((1.55, 1.85), STRUT + "1 cm")
    a = math.radians(55)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    t = (2.0, 3.0)

    def at(d, s):
        return t[0] + d * u[0] + s * n[0], t[1] + d * u[1] + s * n[1]

    c.polygon([at(0, 0), at(0.45, 0.16), at(0.45, -0.16)], fill="#E9D3A7", color="ink", width=0.8)
    c.polygon([at(0.45, 0.16), at(2.1, 0.16), at(2.1, -0.16), at(0.45, -0.16)], fill="#2B6CB0", color="ink", width=0.8)
    c.polygon([at(0, 0), at(0.16, 0.057), at(0.16, -0.057)], fill=CARBON, color=None)
    # 2: piece 0 on the field, from above. The sticky end is 2 cm long, and so is the handle
    block(c, 4.2, 1.1, 8.3, 5.0, fill="white", color="ink", width=1.0)
    block(c, 4.35, 2.05, 6.3, 4.05, fill=TAPE, color=EDGE, width=1.0)
    block(c, 4.83, 2.55, 5.83, 3.55, fill=tint(CARBON, 0.15), color=None)
    block(c, 6.3, 2.05, 8.15, 4.05, fill=tint(EDGE, 0.45), color=EDGE, width=1.0)
    c.text((7.22, 2.95), STRUT + "handle")
    c.text((7.22, 3.5), STRUT + "0")
    c.text((5.33, 1.5), STRUT + "sticky end")
    # 3: two pieces that open, from the side
    x, y = 9.0, 1.75

    def low(d, h):
        return x + d, y + h

    def top(d, h):
        return x + d * math.cos(TILT) + h * math.sin(TILT), y + 0.36 + d * math.sin(TILT) - h * math.cos(TILT)

    for put in (low, top):
        c.path([put(0, 0), put(1.95, 0)], color=EDGE, width=3.0)
        c.path([put(1.95, 0), put(3.7, 0)], color=EDGE, width=6.0)
        for k in range(3):
            c.segment(put(0.88, 0.13 + 0.11 * k), put(1.82, 0.13 + 0.11 * k), color=CARBON, width=2.2)
    c.arrow(top(3.3, -0.2), top(3.3, -0.95), color=LONE, width=1.6)
    c.arrow(low(3.3, -0.15), low(3.3, -0.7), color=LONE, width=1.6)
    c.text((x + 2.6, 1.28), STRUT + "piece 0", pos="left", gap=0)
    c.text((9.0, 3.45), STRUT + "piece 1", pos="right", gap=0)
    for v, words in ((1.8, "1. fill a square"), (6.25, "2. lift it"), (11.0, "3. split it")):
        c.text((v, 0.45), STRUT + words)

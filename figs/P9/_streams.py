"""Rate constants as the widths of streams, for the figures of P9.

    split(c, 1.0, 5.0, 4.0, 11.0, [(2.0, GLOW, 7.0), (3.0, HEAT, 3.0), (0.1, STAR, 1.0)], scale=0.5)

One stream comes from the left and parts into ways out. The height of a stream is its rate constant times scale, and the ways out add up to the
stream that enters. Every stream is measured upright, also where it bends.
"""

import numpy as np
from chb.figlib import FILL, tint


def bend(c, x0, y0, x1, y1, w, color, k=0.62, layer=FILL):
    """A stream of the height w from the middle (x0, y0) to the middle (x1, y1)."""
    x = np.linspace(x0, x1, 60)
    t = (x - x0) / (x1 - x0)
    y = y0 + (y1 - y0) * t * t * (3 - 2 * t)
    c.polygon([*zip(x, y + w / 2, strict=True), *zip(x[::-1], y[::-1] - w / 2, strict=True)], fill=tint(color, k), color=None, layer=layer)
    for s in (1, -1):
        c.path(list(zip(x, y + s * w / 2, strict=True)), color=color, width=0.8, layer=layer)


def head(c, x, y, w, color, long=0.42, k=0.62):
    """The arrow head at the end of a stream of the height w."""
    r = w / 2 + 0.14
    c.polygon([(x, y - r), (x + long, y), (x, y + r)], fill=tint(color, k), color=color, width=0.8, layer=FILL)


def split(c, x0, y0, x1, x2, ways, scale, color="#475569", heads=True):
    """The stream from x0 to x1 in the middle y0, and from there one stream for each way (rate, colour, height of its end) to x2, from the top down."""
    whole = scale * sum(k for k, _, _ in ways)
    c.polygon([(x0, y0 - whole / 2), (x1, y0 - whole / 2), (x1, y0 + whole / 2), (x0, y0 + whole / 2)], fill=tint(color, 0.75), color=None, layer=FILL)
    for s in (1, -1):
        c.segment((x0, y0 + s * whole / 2), (x1, y0 + s * whole / 2), color=color, width=0.8)
    top = y0 + whole / 2
    for k, hue, end in ways:
        w = scale * k
        bend(c, x1, top - w / 2, x2, end, w, hue)
        if heads:
            head(c, x2, end, w, hue)
        top -= w
    return whole

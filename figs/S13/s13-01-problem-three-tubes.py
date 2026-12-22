"""S13, Chapter 1, fig:ray-problem-tubes. Three pupils' drawings of the tube with the cross; only C agrees with the facts."""

import math

from _s13_01 import (
    ELECTRON,
    FULL,
    GLOW,
    cathode,
    electron,
    figure,
    page,
    proton,
    tint,
    tube,
)


def screen(c, x, y, size):
    """The green end seen from the front, with a dark cross of half-length size, or a small dark dot."""
    c.circle((x, y), 0.55, color="muted", width=0.8, fill=tint(GLOW, 0.45))
    if size:
        for a, b in ((0.28 * size, size), (size, 0.28 * size)):
            c.rounded_rect(x - a, y - b, x + a, y + b, 0.01, color="ink", width=0.3, fill="ink")
    else:
        c.circle((x, y), 0.06, color="ink", fill="ink", width=0.3)


@figure("s13-01-problem-three-tubes", size=(FULL, 3.5), kind="apparatus",
        alt="Three drawings of a tube with a cross in it, and beside each the end of the tube from the front. A: the lines start at the plus "
            "plate, which stands below the tube, go to the cross and to the end, with a dark cross. B: the lines start at the minus plate and run round the cross "
            "to one point, and the end has a small dark dot. C: straight lines from the minus plate, and the end has a dark cross.")
def three(c):
    page(c, FULL, 3.5)
    for name, y in (("A", 7.5), ("B", 4.75), ("C", 2.0)):
        end = tube(c, 1.7, y, long=8.2, neck=0.55, belly=1.2, glow=name == "B")
        for a0 in (27, -52) if name != "B" else ():                      # no light behind the cross
            c.path([(end - 1.2 + 1.13 * math.cos(math.radians(a)), y + 1.13 * math.sin(math.radians(a))) for a in range(a0, a0 + 26, 3)],
                   color=GLOW, width=3.2)
        cathode(c, 2.4, y, h=0.7, sign=False)
        electron(c, 1.62, y, 0.15)
        px = 4.0
        c.segment((px, y - 0.95), (px, y - 0.45), color="ink", width=1.0)
        c.rounded_rect(px - 0.35, y - 0.51, px + 0.35, y - 0.43, 0.02, color="ink", width=0.6, fill=tint("#6B7280", 0.35))
        proton(c, px, y - 1.1, 0.15)
        cx = 6.6
        c.rounded_rect(cx - 0.05, y - 0.36, cx + 0.05, y + 0.36, 0.01, color="ink", width=0.5, fill="ink")
        for v in (0.24, 0.0, -0.24) if name != "A" else (0.24, 0.04, -0.16):
            start = (2.52, y + v) if name != "A" else (px + 0.1, y - 0.42)
            c.arrow(start, (cx - 0.1, y + v), color=ELECTRON, width=1.0)
        for s in (1, -1):
            start = (2.52, y + 0.33 * s) if name != "A" else (px + 0.1, y - 0.42)
            if name == "B":
                c.curve([start, (cx - 0.8, y + 0.42 * s), (cx, y + 0.5 * s), (cx + 0.9, y + 0.36 * s), (end - 0.15, y + 0.05 * s)],
                        color=ELECTRON, width=1.0)
            else:
                v = 0.45 * s if name == "C" or s > 0 else -0.5
                stop = 6.95 if name == "A" and s > 0 else end - 0.25         # A: this line ends at the glass of the neck
                k = (stop - start[0]) / (cx - start[0])
                c.segment(start, (stop, start[1] + k * (y + v - start[1])), color=ELECTRON, width=1.0)
        screen(c, 11.9, y, 0 if name == "B" else 0.36)
        c.text((0.5, y), name, pos="center")
    c.text((11.9, 1.0), "the end from the front", pos="below", gap=2)

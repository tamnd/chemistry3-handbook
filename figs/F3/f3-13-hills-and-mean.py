"""F3, Chapter 13, fig:con-hills-and-mean. The outline of a ball with its hills drawn far too high, and the mean width."""

import math

from _f3_13 import DOUBT, FIXED, READ, tint

from chb.figlib import FULL, figure


def hill(t):
    """An invented outline: the height over the mean circle, between -1 and 1."""
    return (0.55 * math.cos(2 * t + 0.6) + 0.35 * math.cos(5 * t) + 0.25 * math.sin(3 * t + 1)) / 1.02


@figure("f3-13-hills-and-mean", size=(FULL, 2.3), kind="drawing",
        alt="On the left a ball with a wavy outline and a dashed round circle through the middle of the waves. On the right three bars on a "
            "scale of nanometres: the widest minus the narrowest width is 69, the skin is 1.8, and the uncertainty of the mean width is 0.2 "
            "and can hardly be seen.")
def hills_and_mean(c):
    n, r, x, y = 180, 2.1, 2.6, 2.5
    pts = [(x + (r + 0.16 * hill(2 * math.pi * k / n)) * math.cos(2 * math.pi * k / n),
            y + (r + 0.16 * hill(2 * math.pi * k / n)) * math.sin(2 * math.pi * k / n)) for k in range(n)]
    c.polygon(pts, fill=tint("#475569", 0.7), color=READ, width=1.0)
    c.path([(x + r * math.cos(2 * math.pi * k / 90), y + r * math.sin(2 * math.pi * k / 90)) for k in range(91)], color=FIXED, width=0.9, dash="dashed")
    c.text((x, y + 0.25), "mean width", pos="center", color=FIXED)
    c.text((x, y - 0.25), "(dashed)", pos="center", color=FIXED)
    c.text((x, -0.25), "(a) hills drawn far too high", pos="center")
    x0, u = 6.6, 6.0 / 70
    for k, (value, words, colour) in enumerate(((69, "widest minus narrowest: 69 nm", READ), (1.76, "thickness of the skin: 1.8 nm", "#8A5A00"),
                                                (0.22, "uncertainty of the mean width: 0.2 nm", DOUBT))):
        h = 3.6 - 1.35 * k
        c.polygon([(x0, h), (x0 + u * value, h), (x0 + u * value, h + 0.42), (x0, h + 0.42)], fill=tint(colour, 0.2), color=colour, width=0.6)
        c.text((x0, h + 0.75), words, pos="right", gap=0)
    c.segment((x0, 0.55), (x0, 4.2), width=0.7)
    c.text((x0 + 3.1, -0.25), "(b) three lengths, one scale", pos="center")

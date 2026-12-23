"""S14, Chapter 11, fig:gia-roll-a-tube. A strip of a layer, half rolled and rolled."""

import math

from _s14_11 import FLAT, LONE, STRUT, View, near, page, paint

from chb.figlib import FULL, figure

N = 8                                               # rings around the tube
W = FLAT * 3 ** 0.5
ROUND = N * W                                        # pm / 100, the width of the strip


def strip(long=6):
    """The strip: places (along the tube, round the tube)."""
    pts = []
    for j in range(long):
        for i in range(N):
            x, y = i * W + (W / 2 if j % 2 else 0), 1.5 * FLAT * j
            pts += [(y, x), (y + FLAT, x)]
    return pts


def bent(pts, turn):
    """The strip bent into a part of a circle with the angle `turn` in degrees, open at the top."""
    if turn < 1:
        return [(x, y - ROUND / 2, 0.0) for x, y in pts]
    a = math.radians(turn)
    r = ROUND / a
    return [(x, r * math.sin((y / ROUND - 0.5) * a), -r * math.cos((y / ROUND - 0.5) * a)) for x, y in pts]


@figure("s14-11-roll-a-tube", size=(FULL, 2.1), kind="crystal",
        alt="Three steps. Left: a flat strip of a layer with its rings of six. Middle: the same strip bent to a gutter. Right: the two long sides have met, and the strip is a tube, with rings of six all round.")
def roll_a_tube(c):
    page(c, FULL, 2.1)
    pts = strip()
    flat = near([(x, y, 0.0) for x, y in pts], FLAT)
    for x, y, turn, words in ((2.3, 3.0, 0, "a strip"), (7.0, 3.0, 215, "bent"), (11.4, 3.0, 360, "a tube")):
        q = bent(pts, turn)
        b = near(q, FLAT, 0.08) if turn == 360 else flat
        mean = [sum(p[k] for p in q) / len(q) for k in range(3)]
        q = [tuple(a - m for a, m in zip(p, mean, strict=True)) for p in q]
        paint(c, View(x, y - 0.2, 0.25, az=22, el=20 if turn else 40), q, b, r=0.08, width=1.5, most=0.75)
        c.text((x, 0.3), STRUT + words)
    for x in (4.55, 9.25):
        c.arrow((x - 0.5, 0.3), (x + 0.5, 0.3), color=LONE, width=1.6)
    assert round(ROUND / math.pi / 10, 2) == 0.63        # nm, the width of the tube

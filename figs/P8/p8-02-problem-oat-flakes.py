import math

from _p8 import ATTRACT, EDGE, GREY, STRUT, WATER, page, tint

from chb.figlib import BACK, FILL, MARK, figure

COLOURS = "real"
W = 4.5
LC = 2.71  # capillary length, mm


@figure("p8-02-problem-oat-flakes", size=(W, 1.9), kind="drawing",
        alt="Two floating rings from the side as two brown boxes in a liquid. The liquid climbs a little at the outer walls and higher between the two. A "
            "dashed line marks the flat liquid far away, and the height between the rings is 1 millimetre. Arrows point inwards.")
def oats(c):
    page(c, W, 1.9)
    y, s = 2.3, 0.42  # cm of the page for 1 mm
    mid, half, wide = 2.54 * W / 2, 0.8, 2.3
    out = lambda d: 0.75 * math.exp(-d / s / LC)  # noqa: E731
    left = [(0.2 + (mid - half - wide - 0.2) * k / 40, y + out(mid - half - wide - 0.2 - (mid - half - wide - 0.2) * k / 40) * 0.45) for k in range(41)]
    right = [(2 * mid - a, b) for a, b in reversed(left)]
    low = 1.0  # height in the middle, mm
    hump = [(mid + half * (-1 + i / 20), y + s * low * math.cosh(half * (-1 + i / 20) / s / LC) * 1.0) for i in range(41)]
    c.path([*left, *hump, *right, (2 * mid - 0.2, 0.3), (0.2, 0.3)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
    for line in (left, hump, right):
        c.path(line, color=EDGE, width=1.6)
    for sign in (-1, 1):
        a = mid + sign * (half + wide / 2)
        c.rounded_rect(a - wide / 2, y - 0.55, a + wide / 2, y + 0.85, 0.12, color="#7A5A2B", width=1.2, fill="#E3C893", layer=FILL)
        c.text((a, y + 0.45), "ring")
        c.arrow((a - sign * 0.2 + sign * 0.5, y + 1.25), (a - sign * 0.7, y + 1.25), color=ATTRACT, width=1.8, layer=MARK)
    c.segment((0.2, y), (2 * mid - 0.2, y), color=GREY, width=0.8, dash="dashed", layer=MARK)
    c.arrow((mid, y), (mid, y + s), color="ink", width=1.0, both=True, layer=MARK)
    c.text((mid, y + 1.0), "1 mm", size="small")
    c.text((mid, 0.8), STRUT + "liquid")

"""P8, Chapter 8: how fat leaves a plate, in four pictures."""

import math

from _p8_08 import ATTRACT, BACK, EDGE, FILL, FULL, GREY, OIL, OILEDGE, REPEL, WATER, coat, figure, page, polar, singles, soap, tint, words

W = 3.2


def plate(c, x):
    c.path([(x, 0.95), (x + W, 0.95), (x + W, 1.35), (x, 1.35)], closed=True, color=GREY, width=1.0, fill=tint(GREY, 0.7), layer=FILL)


def fat(c, mid, r, touch):
    """A cap of fat on the plate: a circle of radius r cut by the plate, touch is the half angle at the bottom that is cut away."""
    pts = [polar(mid, -90 + touch + (360 - 2 * touch) * k / 60, r) for k in range(61)]
    c.path(pts, closed=True, color=OILEDGE, width=1.2, fill=tint(OIL, 0.45), layer=FILL)
    return pts


@figure("p8-08-wash-in-four-steps", size=(FULL, 2.5), kind="story",
        alt="Four pictures of a plate under water. Wet: a flat patch of fat on the plate, with single soap molecules along its edge, tails in "
            "the fat. Lift: the fat has rolled up to a round drop that hardly touches the plate. Hold: two drops float with a coat of heads, "
            "and arrows show that they push each other away. Rinse: the drops leave with the stream, and the plate is clean.")
def wash(c):
    page(c, FULL, 2.5)
    for k, name in enumerate(("1 wet", "2 lift", "3 hold", "4 rinse")):
        x = 0.15 + k * (W + 0.12)
        c.path([(x, 0.95), (x + W, 0.95), (x + W, 5.4), (x, 5.4)], closed=True, color=None, fill=tint(WATER, 0.85), layer=BACK)
        plate(c, x)
        words(c, x + W / 2, 5.8, name)
    # 1: a flat patch
    m, r, t = (0.15 + W / 2, 1.35 - 0.95), 1.6, 126.4
    r = 1.55
    t = 180 - math.degrees(math.acos(0.95 / r))
    fat(c, m, r, t)
    for a in (124, 111, 97, 83, 69, 56):
        p = polar(m, a, r + 0.1)
        soap(c, p, a + 180, -1, 0.36, 0.12, swing=0.03, colour=OILEDGE)
    singles(c, [(0.7, 3.3, 60), (2.6, 3.6, 130), (1.55, 4.5, 20)], length=0.6, r=0.12)
    c.segment((1.55, 3.9), (1.65, 2.35), color=EDGE, width=1.5, arrow="->")
    # 2: rolled up
    x = 0.15 + W + 0.12 + W / 2
    m = (x, 1.35 + 0.85)
    fat(c, m, 0.92, 22)
    for k in range(11):
        a = -52 + 284 * k / 10
        soap(c, polar(m, a, 1.0), a + 180, -1, 0.42, 0.12, bend=20 if k % 2 else -20, swing=0.03, colour=OILEDGE)
    c.segment((x, 3.5), (x, 4.6), color=EDGE, width=2.0, arrow="->")
    # 3: two drops with coats
    x = 0.15 + 2 * (W + 0.12)
    coat(c, (x + 0.88, 2.75), 0.5, 10, length=0.3, r=0.12)
    coat(c, (x + 2.32, 4.0), 0.5, 10, length=0.3, r=0.12)
    for a, b in (((1.35, 3.62), (0.85, 4.35)), ((1.85, 3.13), (2.35, 2.4))):
        c.segment((x + a[0], a[1]), (x + b[0], b[1]), color=REPEL, width=2.0, arrow="->")
    # 4: the stream
    x = 0.15 + 3 * (W + 0.12)
    coat(c, (x + 0.85, 2.7), 0.5, 10, length=0.3, r=0.12, start=70)
    coat(c, (x + 1.9, 4.2), 0.5, 10, length=0.3, r=0.12, start=100)
    c.segment((x + 1.65, 2.7), (x + 2.95, 2.7), color=ATTRACT, width=2.4, arrow="->")
    c.segment((x + 2.6, 4.2), (x + 3.1, 4.2), color=ATTRACT, width=2.4, arrow="->")
    for k, say in enumerate((["soap goes", "to the edge"], ["the fat", "rolls up"], ["coats push", "drops apart"], ["the fat goes", "as fat"])):
        words(c, 0.15 + k * (W + 0.12) + W / 2, 0.42, say, colour="mutedtext", line=0.38)

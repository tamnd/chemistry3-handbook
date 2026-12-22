"""P1, Chapter 4, fig:nuc-cathode-tube. The tube of Crookes with a cross in the way of the ray, after the words of
thomson1906: the glass behind the cross stays dark, in the shape of the cross."""

from _p1_04 import GLOW, METAL, NEG, POS, arc_pts, glass

from chb.figlib import BACK, WIDE, figure, tint


@figure("p1-04-cathode-tube", size=(WIDE, 2.0), kind="apparatus",
        alt="A glass tube seen from the side. The cathode, a round plate at the left end, has a minus sign. Straight blue "
            "rays run from it to the right. A flat cross stands in their way. The glass at the right end glows green, "
            "apart from the part behind the cross. A second drawing shows the right end from the front: a dark cross on "
            "a green disc.")
def cathode_tube(c):
    # the tube: a cylinder with a round end at the right
    top = [(0.4, 2.2), (1.0, 2.5), (6.6, 2.5)]
    end = arc_pts(6.6, 1.5, 1.0, 90, -90, 40)
    low = [(1.0, 0.5), (0.4, 0.8)]
    glass(c, top + end[1:] + low)
    # the glow on the inside of the end, dark between the two rays that touch the cross
    x0, half = 1.15, 0.62
    cx, ch = 3.9, 0.3
    k = ch / half                                         # rays leave the cathode parallel, so the shadow has this height
    for lo, hi in ((0.36, 0.84), (-0.84, -0.36)):
        n = 24
        ys = [lo + (hi - lo) * i / n for i in range(n + 1)]
        c.path([(6.6 + (0.93 ** 2 - y * y) ** 0.5, 1.5 + y) for y in ys], color=GLOW, width=3.2)
    for y in (-0.56, -0.44, 0.44, 0.56):
        c.arrow((x0 + 0.1, 1.5 + y), (6.6 + (0.86 ** 2 - y * y) ** 0.5, 1.5 + y), color=NEG, width=0.8)
    for y in (-0.22, 0, 0.22):
        c.arrow((x0 + 0.1, 1.5 + y), (cx - 0.1, 1.5 + y), color=NEG, width=0.8)
    assert k < 1
    # cathode, anode and cross
    c.rounded_rect(x0 - 0.12, 1.5 - half, x0, 1.5 + half, 0.03, color="ink", width=0.7, fill=tint(METAL, 0.4))
    c.segment((x0 - 0.12, 1.5), (-0.1, 1.5), color="ink", width=1.0)
    c.label((-0.1, 1.5), "-", pos="left", color=NEG, gap=2)
    c.rounded_rect(2.2, 0.55, 2.9, 0.67, 0.03, color="ink", width=0.7, fill=tint(METAL, 0.4))
    c.segment((2.55, 0.55), (2.55, 0.1), color="ink", width=1.0)
    c.text((2.55, 0.1), "+", pos="below", color=POS, gap=2)
    c.rounded_rect(cx - 0.05, 1.5 - ch, cx + 0.05, 1.5 + ch, 0.02, color="ink", width=0.7, fill=tint(METAL, 0.2))
    c.text((x0 - 0.06, 2.6), "cathode", pos="above", gap=2)
    c.text((cx, 2.6), "cross of mica", pos="above", gap=2)
    c.text((2.85, 0.1), "anode", pos="right", gap=0)
    c.text((7.05, 2.6), "glow", pos="above", gap=2, color=GLOW)
    # the end from the front
    x, y = 9.7, 1.5
    c.circle((x, y), 1.0, color="muted", width=0.9, fill=tint(GLOW, 0.45), layer=BACK)
    a, b = 0.3, 0.13
    c.path([(x - b, y - a * 1.6), (x + b, y - a * 1.6), (x + b, y - b), (x + a * 1.6, y - b), (x + a * 1.6, y + b),
            (x + b, y + b), (x + b, y + a * 1.6), (x - b, y + a * 1.6), (x - b, y + b), (x - a * 1.6, y + b),
            (x - a * 1.6, y - b), (x - b, y - b)], closed=True, color=None, fill=tint("#1F2937", 0.25))
    c.text((x, 2.6), "the end from the front", pos="above", gap=2)

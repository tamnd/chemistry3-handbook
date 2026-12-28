"""Two grains and the neck of water between them, cut through the middle. The edge is an arc that touches both grains (angle of
contact zero): (1 + h)² = 1 + (neck + rho)², with the grain radius as unit."""

import math

from _p8 import ATTRACT, EDGE, GRAIN, GREY, REPEL, STRUT, WATER, page, tint

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"
G = 1.0
RHO = 0.16  # small radius of the edge; drawn larger than in the example, where it is 0.05
X = math.sqrt((G + RHO) ** 2 - G ** 2)  # distance of the middle of the arc from the axis
NECK = X - RHO
ANGLE = math.degrees(math.atan2(G, X))
# the example: 10 and 54 µm on grains of 0.20 mm
assert round(1000 * (math.sqrt(0.21 ** 2 - 0.20 ** 2) - 0.010)) == 54


@figure("p8-02-neck-of-water", size=(FULL, 2.9), kind="drawing",
        alt="Two grey round grains above each other touch. Around the place where they touch is a neck of blue water with a hollow edge. A small circle in "
            "the air fits the edge and is marked r1. The half width of the neck is marked r2. Two blue arrows show that the grains are pulled "
            "together.")
def neck(c):
    page(c, FULL, 2.9)
    s, x, y = 2.55, 4.3, 3.68
    for k in (1, -1):
        c.path([(x + s * math.cos(t), y + k * s + s * math.sin(t)) for t in
                [math.radians((180 if k > 0 else 0) + 180 * i / 60) for i in range(61)]], closed=True, color=GREY, width=1.4, fill=tint(GRAIN, 0.6), layer=FILL)
    # the neck: right arc from the lower to the upper grain, then the left one
    half = ANGLE
    right = [(x + s * (X - RHO * math.cos(math.radians(a))), y + s * RHO * math.sin(math.radians(a))) for a in [-half + 2 * half * i / 40 for i in range(41)]]
    top = right[-1]
    left = [(2 * x - p, q) for p, q in right]
    c.path([*right, (x, top[1] + 0.05), *reversed(left), (x, 2 * y - top[1] - 0.05)], closed=True, color=None, fill=tint(WATER, 0.45), layer=BACK)
    for line in (right, left):
        c.path(line, color=EDGE, width=2.0, layer=MARK)
    m = (x + s * X, y)
    c.circle(m, s * RHO, color=REPEL, width=1.0, dash="dashed", layer=MARK)
    c.segment(m, (m[0], y - s * RHO), color=REPEL, width=1.2, layer=MARK)
    c.segment((m[0] + 0.1, y - 0.2), (9.3, 2.3), color="muted", width=0.5, layer=MARK)
    c.text((9.3, 2.3), STRUT + r"$r_1$, middle in the air: counts as $-r_1$", pos="right", gap=2, size="small")
    c.arrow((x, y), (x + s * NECK, y), color=ATTRACT, width=1.6, both=True, layer=MARK)
    c.segment((x + 0.4 * s * NECK, y - 0.05), (x + 0.9, 0.55), color="muted", width=0.5, layer=MARK)
    c.text((9.3, 3.7), STRUT + "in the water: low pressure", pos="right", gap=2, size="small")
    c.segment((x + 0.85 * s * NECK, y + 0.1), (9.3, 3.7), color="muted", width=0.5, layer=MARK)
    c.text((x + 0.9, 0.55), STRUT + "$r_2$, around the neck", pos="right", gap=2, size="small")
    for k in (1, -1):
        c.arrow((x - 1.0, y + 2.3 * k), (x - 1.0, y + 1.3 * k), color=ATTRACT, width=2.4, layer=MARK)
    c.text((x + 1.0, y + 1.9), "grain")
    c.text((x + 1.3, y - 1.9), "grain")

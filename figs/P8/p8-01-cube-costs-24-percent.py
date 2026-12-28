import math

from _p8 import EDGE, GREY, REPEL, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, MAIN, figure

R = (3 / (4 * math.pi)) ** (1 / 3)
assert abs(6 / (4 * math.pi * R * R) - 1.2407) < 0.0005


@figure("p8-01-cube-costs-24-percent", size=(FULL, 2.6), kind="drawing",
        alt="A square with a circle drawn over it, both cut through the middle. The four corners of the square stand out from the "
            "circle and are orange. Four flat caps of the circle stand out from the middles of the sides and are blue.")
def cube_costs(c):
    page(c, FULL, 2.6)
    s, x, y = 4.0, 4.0, 3.3
    r, h = s * R, s / 2
    c.path([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], closed=True, color=None, fill=tint(REPEL, 0.55),
           layer=BACK)
    c.circle((x, y), r, color=None, fill=tint(WATER, 0.45), layer=BACK)
    e = math.sqrt(r * r - h * h)
    t = math.degrees(math.atan2(e, h))
    inner = []
    for q in range(4):
        inner += [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
                  for a in [90 * q + t + (90 - 2 * t) * k / 30 for k in range(31)]]
    c.path(inner, closed=True, color=None, fill=tint(GREY, 0.88), layer=BACK)
    c.path([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], closed=True, color="ink", width=1.4, layer=MAIN)
    c.circle((x, y), r, color=EDGE, width=1.6, dash="dashed", layer=MAIN)
    c.segment((x + 0.93 * h, y + 0.88 * h), (7.9, 5.3), color="muted", width=0.5)
    c.text((7.9, 5.4), STRUT + "corner: much edge for little volume", pos="right", color=REPEL, gap=2)
    c.segment((x + h + 0.2, y), (7.9, 3.5), color="muted", width=0.5)
    c.text((7.9, 3.5), STRUT + "the ball stands out here", pos="right", color=EDGE, gap=2)
    c.text((7.9, 1.9), STRUT + "surface of the cube: 6.00", pos="right", gap=2)
    c.text((7.9, 1.4), STRUT + "surface of the ball: 4.84", pos="right", gap=2)

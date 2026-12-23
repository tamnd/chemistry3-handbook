"""E1, Chapter 2, fig:hai-one-layer. A table top as large as all the hairs of a head, and the conditioner for one layer on it as a cube."""

import math

from _e1 import PLUS, page
from _e1_02 import STRUT, tint

from chb.figlib import FILL, FULL, figure


@figure("e1-02-one-layer-on-a-head", size=(FULL, 2.45), kind="drawing",
        alt="On the left a table from above, 3.6 metres long and 1.22 metres wide, with twelve chairs. On the right a small cube beside a ruler in millimetres. "
            "The cube is 1.8 millimetres high, and it is the mass of 6 milligrams.")
def one_layer(c):
    page(c, FULL, 2.45)
    area = 1e5 * math.pi * 7.0e-5 * 0.20
    long, wide, s = 3.6, area / 3.6, 2.05                # metres, and cm of the drawing for one metre
    mass = area / 0.50e-18 / 6.022e23 * 404.2            # grams
    side = (mass / 1.0) ** (1 / 3) * 10                  # mm, with the density of water
    assert abs(area - 4.4) < 0.01 and abs(mass - 0.0059) < 5e-5 and abs(side - 1.8) < 0.02
    x, y, w, h = 0.75, 1.9, long * s, wide * s
    for k in range(5):
        for up in (0, 1):
            u = x + (k + 0.5) * w / 5
            v = y + h + 0.16 if up else y - 0.52
            c.rounded_rect(u - 0.42, v, u + 0.42, v + 0.36, 0.1, color="ink", width=0.7, fill="#D9C2A3")
    for v in (x - 0.52, x + w + 0.16):
        c.rounded_rect(v, y + h / 2 - 0.42, v + 0.36, y + h / 2 + 0.42, 0.1, color="ink", width=0.7, fill="#D9C2A3")
    c.rounded_rect(x, y, x + w, y + h, 0.12, color="ink", width=1.1, fill="#EAD3B5")
    c.text((x + w / 2, y + h / 2 + 0.25), STRUT + "all the hairs of one head")
    c.text((x + w / 2, y + h / 2 - 0.3), STRUT + "4.4 m²")
    c.text((x + w / 2, 0.8), STRUT + "3.6 m long and 1.2 m wide", color="mutedtext")
    q, m, y0 = 10.0, 0.52, 1.9                           # the ruler: 0.52 cm of the drawing for 1 mm
    a, d = side * m, 0.36 * side * m
    p = (q + 1.0, y0)
    c.path([p, (p[0] + a, p[1]), (p[0] + a, p[1] + a), (p[0], p[1] + a)], closed=True, color="ink", width=0.9, fill=tint(PLUS, 0.55), layer=FILL)
    c.path([(p[0], p[1] + a), (p[0] + a, p[1] + a), (p[0] + a + d, p[1] + a + d), (p[0] + d, p[1] + a + d)], closed=True, color="ink", width=0.9, fill=tint(PLUS, 0.75), layer=FILL)
    c.path([(p[0] + a, p[1]), (p[0] + a + d, p[1] + d), (p[0] + a + d, p[1] + a + d), (p[0] + a, p[1] + a)], closed=True, color="ink", width=0.9, fill=tint(PLUS, 0.35), layer=FILL)
    c.rounded_rect(q + 0.1, y0 - 0.72, q + 3.3, y0, 0.02, color="ink", width=0.8, fill="#FEF9E7")
    for k in range(6):
        c.segment((p[0] + (k - 1) * m, y0), (p[0] + (k - 1) * m, y0 - 0.26), color="ink", width=0.8)
    c.text((q + 1.7, y0 - 1.05), STRUT + "one step: 1 mm", color="mutedtext")
    c.text((q + 1.7, y0 + 2.45), STRUT + "one layer on them")
    c.text((q + 1.7, y0 + 1.95), STRUT + "6 mg", color=PLUS)

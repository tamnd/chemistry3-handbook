"""F2, Chapter 11, fig:air-comes-in. A closed apparatus with five marks: how does air or water still get in? An idea in section, no real set-up."""

import math

from _f2_11 import GLASS, LIQUID, STEEL, WATER, tint
from _f2_label import number

from chb.figlib import WIDE, figure

BLACK = "#4A4A4A"


@figure("f2-11-check-what-comes-in", size=(WIDE, 2.9), kind="drawing",
        alt="A round flask with a liquid in it. Its middle neck carries a funnel with a tap and a liquid. Its left neck has a rubber stopper. A rubber hose goes to its right neck. Five "
            "numbers: 1 the joint between the funnel and the flask, 2 the stopper, 3 the wall of the hose, 4 the liquid in the funnel, 5 the inner wall of the flask, with drops on it.")
def comes_in(c):
    c.view(0, 10.7, 0, 7.3)
    x, y, r = 5.0, 2.05, 1.75
    # liquid in the flask
    a0 = math.asin(0.45 / r)
    low = [(x + r * math.cos(t), y + r * math.sin(t)) for t in [math.pi + a0 + (math.pi - 2 * a0) * i / 40 for i in range(41)]]
    c.polygon(low, fill=tint(LIQUID, 0.6), color=None)
    c.segment(low[0], low[-1], color=LIQUID, width=0.8)
    c.circle((x, y), r, color=GLASS, width=1.8)
    # necks: left, middle, right
    for px, py, qx, qy, w in ((x - 1.05, y + 1.3, x - 1.95, y + 2.25, 0.3), (x, y + 1.62, x, y + 2.75, 0.32), (x + 1.05, y + 1.3, x + 1.95, y + 2.25, 0.3)):
        d = math.hypot(qx - px, qy - py)
        nx, ny = -(qy - py) / d * w, (qx - px) / d * w
        c.polygon([(px + nx, py + ny), (qx + nx, qy + ny), (qx - nx, qy - ny), (px - nx, py - ny)], fill="white", color=None)
        c.segment((px + nx, py + ny), (qx + nx, qy + ny), color=GLASS, width=1.6)
        c.segment((px - nx, py - ny), (qx - nx, qy - ny), color=GLASS, width=1.6)
    # stopper on the left, hose on the right
    for s in (-1, 1):
        d = math.hypot(0.9, 0.95)
        ux, uy = s * 0.9 / d, 0.95 / d
        ex, ey = x + s * 1.95, y + 2.25
        quad = [(ex - 0.45 * ux - 0.25 * uy, ey - 0.45 * uy + 0.25 * ux), (ex + 0.35 * ux - 0.38 * uy, ey + 0.35 * uy + 0.38 * ux),
                (ex + 0.35 * ux + 0.38 * uy, ey + 0.35 * uy - 0.38 * ux), (ex - 0.45 * ux + 0.25 * uy, ey - 0.45 * uy - 0.25 * ux)]
        c.polygon(quad, fill=tint(BLACK, 0.45), color=BLACK, width=0.9)
    c.path([(7.0, 4.36), (7.45, 4.8), (8.1, 5.02), (9.1, 4.75), (10.4, 4.7)], smooth=True, color=BLACK, width=7.0)
    c.path([(7.0, 4.36), (7.45, 4.8), (8.1, 5.02), (9.1, 4.75), (10.4, 4.7)], smooth=True, color="white", width=4.2)
    c.text((10.5, 5.15), "to the gas", pos="left", gap=0)
    # funnel with tap
    c.polygon([(x - 0.62, 5.95), (x - 0.62, 5.7), (x - 0.13, 5.25), (x + 0.13, 5.25), (x + 0.62, 5.7), (x + 0.62, 6.3), (x - 0.62, 6.3)], fill=tint(LIQUID, 0.6), color=None)
    c.path([(x - 0.62, 6.95), (x - 0.62, 5.7), (x - 0.13, 5.25), (x - 0.13, 4.0)], color=GLASS, width=1.6)
    c.path([(x + 0.62, 6.95), (x + 0.62, 5.7), (x + 0.13, 5.25), (x + 0.13, 4.0)], color=GLASS, width=1.6)
    c.polygon([(x - 0.24, 4.35), (x + 0.24, 4.35), (x + 0.28, 4.9), (x - 0.28, 4.9)], fill=tint(GLASS, 0.6), color=GLASS, width=1.2)
    c.rounded_rect(x - 0.72, 6.95, x + 0.72, 7.2, 0.06, fill=tint(STEEL, 0.4), color=STEEL, width=0.8)
    c.circle((x, 5.08), 0.13, fill=STEEL, color=None)
    c.segment((x - 0.45, 5.08), (x + 0.45, 5.08), color=STEEL, width=2.0)
    # water on the wall
    for t in (12, 24, 148, 160, 172):
        q = (x + (r - 0.11) * math.cos(math.radians(t)), y + (r - 0.11) * math.sin(math.radians(t)))
        c.circle(q, 0.075, fill=WATER, color=None)
    for n, p, q in ((1, (3.7, 5.55), (4.72, 4.65)), (2, (1.8, 5.2), (2.74, 4.66)), (3, (8.0, 5.75), (8.0, 5.12)), (4, (6.6, 6.35), (5.4, 6.0)), (5, (8.0, 2.6), (6.72, 2.4))):
        c.segment(p, q, color="muted", width=0.7)
        number(c, p, n)

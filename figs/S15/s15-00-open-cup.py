"""S15, The kit and the safety rules, fig:s15-open-cup. Soda and vinegar in an open cup, and the same in a shut bottle."""

from _s15 import GREY, MARK, STRUT, WATER, open_cup, page
from _s15_06 import cross, mol, tick, way

from chb.figlib import FILL, FULL, figure, tint

RED = "#B91C1C"


@figure("s15-00-open-cup", size=(FULL, 2.6), kind="drawing",
        alt="On the left, with a tick, a wide open cup with vinegar and foam. Molecules of carbon dioxide run over the rim on both sides and away. On the right, with a cross, a shut bottle with "
            "the same liquid. Many molecules of carbon dioxide are crowded under the cap, and arrows press outward on the wall.")
def f(c):
    page(c, FULL, 2.6)
    y = 0.95
    c.segment((0.3, y), (6.4, y), color="muted", width=0.8)
    c.segment((7.4, y), (13.1, y), color="muted", width=0.8)
    tick(c, 1.55, 6.05, 0.22)
    c.text((2.0, 6.05), STRUT + "in an open cup", pos="right", gap=0)
    cross(c, 8.75, 6.05, 0.2)
    c.text((9.2, 6.05), STRUT + "never in a shut bottle", pos="right", gap=0)
    open_cup(c, 3.35, y, 3.2, 1.5, 0.42)
    for k in range(8):
        c.circle((2.3 + 0.3 * k, y + 0.67 + 0.05 * (k % 2)), 0.09 + 0.02 * (k % 3), n=16, width=0.5, fill="white")
    for s in (-1, 1):
        way(c, [(3.35 + s * u, v) for u, v in ((0.75, 2.75), (1.5, 3.05), (2.05, 2.6), (2.35, 1.9), (2.7, 1.45))])
    for x, v, turn in ((3.3, 2.35, 10), (2.75, 3.4, -30), (4.1, 3.45, 35), (0.75, 2.75, 60), (6.0, 2.8, -50), (3.45, 3.9, 0)):
        mol(c, x, v, "CO2", r=0.17, turn=turn)
    c.text((3.35, 4.75), STRUT + "the gas runs over the rim", color=MARK)
    x, w = 10.25, 1.25                                             # half of the width of the bottle
    body = [(x - w, y), (x + w, y), (x + w, y + 2.6), (x + 0.45, y + 3.35), (x + 0.45, y + 4.0), (x - 0.45, y + 4.0), (x - 0.45, y + 3.35), (x - w, y + 2.6)]
    c.path([(x - w, y), (x + w, y), (x + w, y + 0.85), (x - w, y + 0.85)], closed=True, color=None, fill=tint(WATER, 0.72), layer=FILL)
    c.segment((x - w, y + 0.85), (x + w, y + 0.85), color=WATER, width=0.8)
    c.path(body, closed=True, width=1.3)
    c.rounded_rect(x - 0.58, y + 3.95, x + 0.58, y + 4.4, 0.06, width=1.0, fill=tint(GREY, 0.5))
    for u, v, turn in ((0.09, 1.81, 5), (-0.23, 2.80, 178), (-0.24, 1.21, 165), (0.89, 1.96, 86),
                       (0.00, 3.42, 126), (-0.73, 2.19, 15), (0.35, 2.43, 53), (0.71, 1.27, 169), (-0.79, 1.60, 46)):
        mol(c, x + u, y + v, "CO2", r=0.17, turn=turn)
    for s in (-1, 1):
        for v in (1.4, 2.2):
            c.arrow((x + s * (w + 0.08), y + v), (x + s * (w + 0.75), y + v), color=RED, width=1.4)
    c.text((x, 0.45), STRUT + "the gas has no way out, and the bottle can burst", color=RED)
    c.text((3.35, 0.45), STRUT + "the pressure stays as it is", color="mutedtext")

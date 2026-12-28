from _p8_03 import EDGE, GREY, LEAF, MARK, METAL, PULL, STRUT, WATER, area, cap, dot, ground, math, page, sin, cos

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-up-arrow-too", size=(0.95 * FULL, 2.4), kind="drawing",
        alt="A drop on a soft jelly from the side. At both rims the jelly is drawn up into a pointed ridge, and below the drop it is pushed "
            "down. An arrow at the rim points up, and four small arrows below the drop point down.")
def up_arrow(c):
    page(c, 0.95 * FULL, 2.4)
    x, y, a, th = 5.6, 2.3, 2.7, 80

    def surface(u):
        d = min(abs(u - (x - a)), abs(u - (x + a)))
        ridge = 0.55 * math.exp(-d / 0.28)
        inside = -0.3 * (1 - math.exp(-d / 0.5)) if abs(u - x) < a else 0
        return y + ridge + inside

    us = sorted([0.4 + 11.9 * i / 400 for i in range(401)] + [x - a, x + a])
    line = [(u, surface(u)) for u in us]
    ground(c, line, 0.95, LEAF, METAL, 0.72)
    top = y + 0.55
    o = cap(x, top, 2 * a, th)
    area(c, [*o, *[q for q in line if abs(q[0] - x) <= a]], WATER, 0.75)
    c.path(o, color=EDGE, width=1.5)
    for s in (-1, 1):
        p = (x + s * a, top)
        c.arrow(p, (p[0], p[1] + 1.35), color=PULL, width=2.0, layer=MARK)
        dot(c, p, r=0.08)
    c.arrow((x + a, top), (x + a - 1.35 / sin(th) * cos(th), top + 1.35), color=EDGE, width=1.4, layer=MARK)
    for i in range(4):
        u = x - 1.5 + i
        c.arrow((u, y + 0.35), (u, y - 0.25), color=EDGE, width=1.3, layer=MARK)
    c.text((x + a + 0.15, top + 1.1), STRUT + r"$\gamma\sin\theta_\mathrm{c}$ pulls the rim up", pos="right", color=PULL)
    c.text((x + a + 0.55, y + 0.35), STRUT + "ridge", pos="right", color=METAL)
    c.text((x, top + 1.2), STRUT + "the drop pushes down", color=EDGE)
    c.text((x, 1.35), STRUT + "soft jelly", color=LEAF)
    c.text((6.3, 0.4), STRUT + "ridge on a jelly of $10^4$ Pa: 7 µm \\qquad on glass: a hundredth of an atom", color=GREY)

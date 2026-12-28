from _p8_03 import EDGE, GREY, MARK, METAL, PULL, STRUT, area, cos, dot, floor, page, sin

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-three-arrows", size=(FULL, 2.75), kind="drawing",
        alt="The rim of a drop on acrylic glass, enlarged. From the rim an arrow of 41 goes to the left along the dry floor, an arrow of "
            "25 goes to the right along the covered floor, and an arrow of 72.5 goes up along the surface of the water at 77.6 degrees. "
            "The part of the last arrow along the floor is 15.6.")
def three_arrows(c):
    page(c, FULL, 2.75)
    k, p, th = 0.063, (6.2, 1.75), 77.6                      # cm for 1 mN/m
    g, sl = 72.5, 25.0
    along = g * cos(th)
    sg = sl + along
    assert abs(along - 15.6) < 0.05
    floor(c, 0.4, 13.0, p[1], depth=0.45)
    big = 14.0
    arc = [(p[0] + big * (sin(th) - sin(th - t)), p[1] + big * (cos(th - t) - cos(th))) for t in [0.5 * i for i in range(48)]]
    arc = [q for q in arc if q[1] < 6.75]
    area(c, [*arc, (13.0, arc[-1][1]), (13.0, p[1])], "#1F6FB8", 0.8)
    c.path(arc, color=EDGE, width=1.2)
    tip = (p[0] + k * g * cos(th), p[1] + k * g * sin(th))
    c.segment(tip, (tip[0], p[1]), color="muted", width=0.7, dash="dashed", layer=MARK)
    c.arrow(p, (p[0] - k * sg, p[1]), color=METAL, width=2.6, layer=MARK)
    c.arrow(p, (p[0] + k * sl, p[1]), color=PULL, width=2.6, layer=MARK)
    c.arrow(p, tip, color=EDGE, width=2.6, layer=MARK)
    c.arc(p, 0.6, 0, th, color="ink", width=1.0, layer=MARK)
    c.text((p[0] + 1.05, p[1] + 0.95), "77.6°", pos="right", gap=1)
    dot(c, p, r=0.1)
    c.text((p[0] - k * sg, p[1] + 0.1), STRUT + r"dry solid, $\gamma_\mathrm{sg}$: 40.6", pos="above", color=METAL)
    c.text((p[0] + k * sl + 0.1, p[1] + 0.32), STRUT + r"covered solid, $\gamma_\mathrm{sl}$: 25.0", pos="right", color=PULL)
    c.text((tip[0] - 0.15, tip[1] - 0.1), STRUT + r"water, $\gamma$: 72.5", pos="left", color=EDGE)
    y = p[1] - 0.72
    for x, w, color in ((p[0] - k * sg, along, EDGE), (p[0] - k * sg + k * along, sl, PULL)):
        c.path([(x, y - 0.12), (x + k * w, y - 0.12), (x + k * w, y + 0.12), (x, y + 0.12)], closed=True, color=color, width=0.9,
               fill="white", layer=MARK)
    c.text((p[0] + 0.15, y), STRUT + r"$15.6 + 25.0 = 40.6$ mN/m", pos="right")
    c.text((p[0] - k * sg - 0.1, y), STRUT + r"$\gamma\cos\theta_\mathrm{c} + \gamma_\mathrm{sl}$", pos="left")
    c.text((1.2, 5.6), STRUT + "air", color=GREY)
    c.text((11.5, 5.6), STRUT + "water", color=EDGE)

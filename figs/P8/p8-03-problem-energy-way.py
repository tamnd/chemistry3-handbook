from _p8_03 import EDGE, FILL, GLASS, GREY, MARK, METAL, PULL, STRUT, WATER, area, box, cos, dot, page, sin

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("p8-03-problem-energy-way", size=(0.95 * FULL, 2.4), kind="drawing",
        alt="The rim of a drop from near. The surface of the water meets the floor at the contact angle. A dashed line shows the surface after "
            "the rim has moved out by a small step d x. A short upright line from the old rim to the new surface cuts off a small triangle "
            "at the floor.")
def energy(c):
    page(c, 0.95 * FULL, 2.4)
    y, th, p, dx, ln = 1.5, 50, 6.0, 1.9, 5.6
    box(c, 0.4, 0.6, 12.4, y, GLASS, 0.6)
    c.segment((0.4, y), (12.4, y), color=METAL, width=1.4)
    old, new = (p, y), (p + dx, y)
    far = (p - ln * cos(th), y + ln * sin(th))
    area(c, [(0.4, y), old, far, (0.4, far[1])], WATER, 0.7, FILL)
    top = (new[0] - ln * cos(th), y + ln * sin(th))
    area(c, [old, new, top, far], WATER, 0.88, FILL)
    c.segment(old, far, color=EDGE, width=2.0, layer=MAIN)
    c.segment(new, top, color=EDGE, width=1.6, dash="dashed", layer=MAIN)
    # the perpendicular from the old rim to the new surface
    q = (new[0] - dx * cos(th) * cos(th), y + dx * cos(th) * sin(th))
    c.segment(old, q, color=GREY, width=0.9, layer=MARK)
    c.segment(old, new, color=PULL, width=3.0, layer=MARK)
    c.segment(q, new, color=PULL, width=3.0, layer=MARK)
    c.text(((old[0] + new[0]) / 2, y - 0.35), STRUT + r"$\mathrm{d}x$", color=PULL)
    c.text((q[0] + 0.65, q[1] + 0.05), STRUT + r"?", pos="right", color=PULL)
    c.arc(old, 0.8, 180 - th, 180, color="ink", width=1.0)
    c.label((old[0] - 0.85, y + 0.42), r"\theta_\mathrm{c}", pos="left")
    dot(c, old)
    dot(c, new)
    c.text((1.4, 3.3), STRUT + "water")
    c.text((9.9, 4.4), STRUT + "air", color=GREY)
    c.text((1.4, 1.05), STRUT + "solid")
    c.text((old[0] - 0.05, y - 0.35), STRUT + "old rim", pos="left", color=GREY)
    c.text((new[0] + 0.05, y - 0.35), STRUT + "new rim", pos="right", color=GREY)

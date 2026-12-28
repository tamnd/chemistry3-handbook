from _p8_03 import EDGE, FILL, GREY, MARK, PULL, STRUT, WATER, area, bowl, box, dot, page, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-why-it-stops", size=(FULL, 2.75), kind="drawing",
        alt="Left, a tube in water with three marked points: A in the air above the hollow surface, B below the surface, C inside the tube at "
            "the height of the water outside. Right, the pressure against the height. Going up from C it falls along a straight line to B, "
            "and at the surface it jumps back to the pressure of the air.")
def stops(c):
    page(c, FULL, 2.75)
    y, h, x, r = 1.5, 3.4, 3.0, 0.62
    box(c, 0.3, 0.4, 5.7, y, WATER, 0.75)
    c.segment((0.3, y), (5.7, y), color=EDGE, width=1.4, layer=FILL)
    tube(c, x, 0.75, 6.4, r, 0.16)
    m = bowl(x, y + h + r, r, 3)
    area(c, [(x - r, 0.75), (x + r, 0.75), *m[::-1]], WATER, 0.65, FILL)
    c.path(m, color=EDGE, width=1.8, layer=MARK)
    pts = {"A": y + h + 0.45, "B": y + h - 0.25, "C": y}
    for n, q in pts.items():
        dot(c, (x, q))
        c.text((x - 0.13, q + (0.0 if n != "C" else 0.18)), STRUT + n, pos="left")
    c.segment((x + 0.9, y + h), (11.9, y + h), color=GREY, width=0.6, dash="dotted")
    c.segment((5.7, y), (11.9, y), color=GREY, width=0.6, dash="dotted")
    c.text((4.7, 0.95), STRUT + "water")
    c.text((1.2, 5.6), STRUT + "air", color=GREY)
    # the pressure against the height
    a, b = 8.4, 11.6
    c.arrow((7.6, y), (7.6, 6.35), color=GREY, width=0.9)
    c.text((7.75, 6.45), STRUT + "height", pos="right", color=GREY)
    c.arrow((7.6, y), (12.6, y), color=GREY, width=0.9)
    c.text((13.1, y - 0.4), STRUT + "pressure", pos="left", color=GREY)
    c.segment((b, y), (a, y + h), color=EDGE, width=2.2)
    c.segment((a, y + h), (b, y + h), color=PULL, width=2.0)
    c.segment((b, y + h), (b, 6.2), color=EDGE, width=2.2)
    for n, q in (("C", (b, y)), ("B", (a, y + h)), ("A", (b, y + h + 0.45))):
        dot(c, q)
        c.text((q[0] + (0.15 if n != "B" else -0.15), q[1] + (0.22 if n != "A" else 0)), STRUT + n, pos="right" if n != "B" else "left")
    c.text((10.0, y + h + 0.3), STRUT + "the curve", color=PULL)
    c.text((9.1, 2.85), STRUT + "the column", color=EDGE)
    c.text((b, y - 0.4), STRUT + "air", pos="left")

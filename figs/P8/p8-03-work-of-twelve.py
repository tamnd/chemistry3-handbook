from _p8_03 import EDGE, GREY, OILEDGE, STRUT, cos, page, tint

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

COLOURS = "real"
TENSION = {"water": 72.5, "glycerol": 63.4, "ethylene glycol": 48.43}
ANGLES = {"Teflon": (107.2, 102.0, 81.8), "nylon": (91.0, 75.2, 57.0), "acrylic glass": (77.6, 77.8, 54.9), "glass": (43.7, 53.1, 27.7)}
COLOUR = {"water": EDGE, "glycerol": OILEDGE, "ethylene glycol": "#15803D"}


def mark(c, p, liquid):
    x, y = p
    r, col = 0.13, COLOUR[liquid]
    if liquid == "water":
        c.circle(p, r, color=col, width=1.2, fill=col, layer=MARK)
    elif liquid == "glycerol":
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, color=col, width=1.2, fill=tint(col, 0.6), layer=MARK)
    else:
        c.path([(x - 0.16, y - 0.12), (x + 0.16, y - 0.12), (x, y + 0.17)], closed=True, color=col, width=1.4, fill="#FFFFFF", layer=MARK)


@figure("p8-03-work-of-twelve", size=(0.95 * FULL, 2.45), kind="graph",
        alt="Four rows, one for each solid, and three marks in each row for water, glycerol and ethylene glycol. On Teflon the work of "
            "adhesion is 51, 50 and 55 millijoules for each square metre, on nylon 71, 80 and 75, on acrylic glass 88, 77 and 76, on glass "
            "125, 101 and 91.")
def twelve(c):
    page(c, 0.95 * FULL, 2.45)
    f = ph.Frame(c, (0, 140), (0, 4), box=(2.4, 1.6, 12.2, 5.3))
    f.axes("", "", xticks=[0, 20, 40, 60, 80, 100, 120, 140], yticks=[])
    for i, (solid, angles) in enumerate(ANGLES.items()):
        y = 3.5 - i
        works = [g * (1 + cos(a)) for g, a in zip(TENSION.values(), angles, strict=True)]
        c.segment(f(0, y), f(140, y), color=tint(GREY, 0.6), width=0.7)
        c.segment(f(min(works), y), f(max(works), y), color=GREY, width=2.4)
        for k, (liquid, w) in enumerate(zip(TENSION, works, strict=True)):
            mark(c, (f(w, y)[0], f(w, y)[1] + (0.17, -0.17, 0)[k]), liquid)
        c.text((2.25, f(0, y)[1]), STRUT + solid, pos="left")
    c.text((7.3, 0.85), STRUT + "work of adhesion, mJ/m²")
    for x, liquid in ((2.6, "water"), (5.4, "glycerol"), (8.6, "ethylene glycol")):
        mark(c, (x, 5.75), liquid)
        c.text((x + 0.25, 5.75), STRUT + liquid, pos="right", color=COLOUR[liquid])

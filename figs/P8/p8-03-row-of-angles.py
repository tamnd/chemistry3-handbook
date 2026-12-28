from _p8_03 import GLASS, GREY, LEAF, STRUT, body, cap, floor, foot, page

from chb.figlib import FULL, figure

COLOURS = "real"
ROW = [("clean glass", "0°", 0, GLASS), ("glass", "43.7°", 43.7, GLASS), ("acrylic glass", "77.6°", 77.6, GLASS),
       ("Teflon", "107.2°", 107.2, "#C9CED6"), ("cabbage leaf", "161°", 161, LEAF)]


@figure("p8-03-row-of-angles", size=(FULL, 1.35), kind="drawing",
        alt="Five drops of the same volume from the side. On clean glass, 0 degrees, a flat film. On glass, 43.7 degrees, a flat cap. On "
            "acrylic glass, 77.6 degrees, nearly half a ball. On Teflon, 107.2 degrees, more than half a ball. On a cabbage leaf, 161 "
            "degrees, nearly a whole ball.")
def row_of_angles(c):
    page(c, FULL, 1.35)
    y, v, step = 1.75, 0.62, 2.68
    for n, (name, deg, th, colour) in enumerate(ROW):
        x = 1.37 + n * step
        floor(c, x - 1.2, x + 1.2, y, colour, 0.28)
        if th:
            body(c, cap(x, y, foot(v, th), th), width=1.4)
        else:
            body(c, [(x - 1.2, y), (x + 1.2, y), (x + 1.2, y + 0.1), (x - 1.2, y + 0.1)], width=1.0)
        c.text((x, 1.05), STRUT + deg)
        c.text((x, 0.5), STRUT + name, color=GREY)

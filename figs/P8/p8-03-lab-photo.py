from _p8_03 import EDGE, FILL, GREY, MAIN, MARK, METAL, STRUT, WATER, area, body, cap, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-lab-photo", size=(FULL, 2.3), kind="drawing",
        alt="A table from the side. From left to right: a phone that lies on two books, a plastic cup turned over with a drop on its bottom, an "
            "upright white sheet, and behind it the daylight of a window. Far to the right, behind a break in the table, stands a cup of water. "
            "A dashed line joins the lens and the foot of the drop.")
def lab(c):
    page(c, FULL, 2.3)
    t, level = 1.25, 3.05
    c.segment((0.2, t), (10.6, t), color=METAL, width=2.0)
    c.segment((11.2, t), (13.3, t), color=METAL, width=2.0)
    for x in (10.6, 11.2):
        c.polyline([(x, t - 0.35), (x + 0.1, t - 0.1), (x - 0.1, t + 0.1), (x, t + 0.35)], color=GREY, width=0.9)
    # books and phone
    for i, col in enumerate(("#B7791F", "#0D9488")):
        y = t + i * 0.72
        c.path([(0.4, y), (3.2, y), (3.2, y + 0.72), (0.4, y + 0.72)], closed=True, color=METAL, width=0.9, fill=tint(col, 0.6), layer=FILL)
        c.text((1.8, y + 0.36), STRUT + "book")
    y = t + 1.44
    c.rounded_rect(0.7, y, 3.0, y + 0.72, 0.12, color="ink", width=1.2, fill=tint(GREY, 0.55))
    c.rounded_rect(2.98, level - 0.13, 3.12, level + 0.13, 0.03, color="ink", width=1.0, fill="ink")
    c.text((1.8, y + 0.36), STRUT + "phone")
    # the cup, turned over, and the drop
    x = 5.7
    c.path([(x - 0.95, t), (x + 0.95, t), (x + 0.72, level), (x - 0.72, level)], closed=True, color=METAL, width=1.1, fill=tint("#8AA4B0", 0.75), layer=MAIN)
    body(c, cap(x, level, 0.55, 85), width=1.1, layer=MARK)
    c.segment((3.15, level), (7.55, level), color=GREY, width=0.8, dash="dashed")
    c.text((x, t + 0.75), STRUT + "plastic cup")
    c.text((x, level + 0.85), STRUT + "drop")
    # the sheet and the light
    c.path([(7.6, t), (7.72, t), (7.72, 4.7), (7.6, 4.7)], closed=True, color=METAL, width=0.8, fill="#FFFFFF", layer=MAIN)
    c.text((7.66, 5.1), STRUT + "white sheet")
    for d in (-0.5, 0.1, 0.7):
        c.arrow((9.4, level + d), (8.0, level + d), color="#B45309", width=1.0)
    c.text((9.35, 4.35), STRUT + "daylight")
    # the cup of water
    x = 12.3
    area(c, [(x - 0.45, t), (x + 0.45, t), (x + 0.58, t + 0.8), (x - 0.58, t + 0.8)], WATER, 0.65, FILL)
    c.segment((x - 0.58, t + 0.8), (x + 0.58, t + 0.8), color=EDGE, width=1.2, layer=MAIN)
    c.path([(x - 0.68, t + 1.45), (x - 0.45, t), (x + 0.45, t), (x + 0.68, t + 1.45)], color=METAL, width=1.3, layer=MARK)
    c.text((x, t + 1.8), STRUT + "cup of water")
    c.arrow((3.1, 0.8), (11.7, 0.8), color=GREY, width=0.9, both=True)
    c.text((7.4, 0.4), STRUT + "an arm's length", color=GREY)

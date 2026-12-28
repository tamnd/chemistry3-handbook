from _p8_03 import EDGE, FILL, GREY, MAIN, MARK, METAL, STRUT, WATER, WAX, area, body, cap, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-lab-photo", size=(FULL, 2.3), kind="drawing",
        alt="A table from the side. From left to right: a phone that lies on two books, a plastic cup turned over with a drop on its bottom, an "
            "upright white sheet, and a lamp a hand's width behind it. Far to the right, behind a break in the table, stands a cup of water. "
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
    # the sheet and the lamp
    c.path([(7.6, t), (7.72, t), (7.72, 4.7), (7.6, 4.7)], closed=True, color=METAL, width=0.8, fill="#FFFFFF", layer=MAIN)
    c.text((7.66, 5.1), STRUT + "white sheet")
    c.path([(9.2, t), (9.9, t), (9.9, t + 0.1), (9.62, t + 0.1), (9.62, level - 0.1), (9.48, level - 0.1), (9.48, t + 0.1), (9.2, t + 0.1)], closed=True,
           color=METAL, width=0.9, fill=tint(GREY, 0.5), layer=MAIN)
    c.path([(9.05, level - 0.45), (9.05, level + 0.75), (9.75, level + 0.45), (9.75, level - 0.15)], closed=True, color=METAL, width=1.0, fill=tint(WAX, 0.7), layer=MAIN)
    for d in (-0.2, 0.15, 0.5):
        c.arrow((8.9, level + d), (8.0, level + d), color="#B45309", width=1.0)
    c.text((9.75, 4.35), STRUT + "cool LED lamp")
    # the cup of water
    x = 12.3
    area(c, [(x - 0.45, t), (x + 0.45, t), (x + 0.58, t + 0.8), (x - 0.58, t + 0.8)], WATER, 0.65, FILL)
    c.segment((x - 0.58, t + 0.8), (x + 0.58, t + 0.8), color=EDGE, width=1.2, layer=MAIN)
    c.path([(x - 0.68, t + 1.45), (x - 0.45, t), (x + 0.45, t), (x + 0.68, t + 1.45)], color=METAL, width=1.3, layer=MARK)
    c.text((x, t + 1.8), STRUT + "cup of water")
    for x0, x1, words in ((3.15, 4.75, ""), (7.75, 9.05, "a hand's width"), (9.9, 11.7, "an arm's length")):
        if words:
            c.arrow((x0, 0.8), (x1, 0.8), color=GREY, width=0.9, both=True)
            c.text(((x0 + x1) / 2 + (0.35 if x0 > 9 else -0.35), 0.4), STRUT + words, color=GREY)

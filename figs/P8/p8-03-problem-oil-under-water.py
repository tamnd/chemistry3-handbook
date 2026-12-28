from _p8_03 import EDGE, GLASS, GREY, OIL, OILEDGE, STRUT, WATER, angle_in, body, box, cap, floor, foot, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-problem-oil-under-water", size=(FULL, 1.75), kind="drawing",
        alt="The same solid three times. First a drop of water in air with the angle theta 1 inside the water. Then a drop of oil in air with "
            "theta 2 inside the oil. Then a drop of oil under water with theta 3 inside the oil.")
def oil(c):
    page(c, FULL, 1.75)
    y = 1.2
    for i, (liquid, around, th, words) in enumerate((("water", "air", 60, r"\theta_1"), ("oil", "air", 35, r"\theta_2"), ("oil", "water", 100, r"\theta_3"))):
        x0 = 0.25 + i * 4.5
        x = x0 + 1.95
        wet = around == "water"
        box(c, x0, y, x0 + 3.9, 4.2, WATER if wet else GREY, 0.8 if wet else 0.93)
        floor(c, x0, x0 + 3.9, y, GLASS, 0.35)
        w = foot(1.7 if th > 50 else 1.1, th)
        body(c, cap(x, y, w, th), WATER if liquid == "water" else OIL, EDGE if liquid == "water" else OILEDGE, 0.6 if liquid == "water" else 0.4, 1.5)
        angle_in(c, (x - w / 2, y), th, "left", 0.42)
        c.label((x - w / 2 - 0.12, y + 0.35), words, pos="left")
        c.text((x0 + 3.2, 3.8), STRUT + around, color=EDGE if wet else GREY)
        c.text((x, 0.45), STRUT + f"{liquid} in {around}")

from _p8_03 import EDGE, FILL, GRAIN, GREY, MAIN, OILEDGE, STRUT, WATER, angle_in, box, cap, height, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-ore-on-bubbles", size=(FULL, 2.6), kind="drawing",
        alt="Left, a bubble in water sits on a grain with a brown greasy coat. The angle through the water at its rim is large, and an "
            "arrow points up. Right, a grain without a coat lies below another bubble. Water stays between them, and an arrow points down.")
def ore(c):
    page(c, FULL, 2.6)
    box(c, 0.2, 0.75, 13.2, 6.4, WATER, 0.8)
    x, y, th, w = 3.2, 2.6, 75, 2.6                # th: the angle through the water
    c.path(cap(x, y, w, 180 - th), closed=True, color=EDGE, width=1.5, fill="#FFFFFF", layer=FILL)
    w = w / 2
    rock = [(x - w - 0.5, y), (x + w + 0.55, y), (x + w + 0.2, y - 0.8), (x + 0.5, y - 1.2), (x - w + 0.1, y - 1.0)]
    c.path(rock, closed=True, color=OILEDGE, width=3.0, fill=tint(GRAIN, 0.35), layer=MAIN)
    angle_in(c, (x + w, y), 180 - th, "right", 0.42, out=True)
    c.text((x, y + 0.55 * height(2 * w, 180 - th)), STRUT + "air", color=GREY)
    c.text((x, y - 0.55), STRUT + "ore")
    c.arrow((x + 2.6, 2.6), (x + 2.6, 4.4), color=GREY, width=1.6)
    c.text((x, 0.35), STRUT + "greasy coat: held by the bubble")
    x = 9.8
    c.circle((x, 4.75), 1.25, color=EDGE, width=1.5, fill="#FFFFFF", layer=FILL)
    c.text((x, 4.75), STRUT + "air", color=GREY)
    rock = [(x - 1.8, 2.5), (x + 1.85, 2.6), (x + 1.5, 1.8), (x + 0.5, 1.35), (x - 1.2, 1.55)]
    c.path(rock, closed=True, color="ink", width=1.1, fill=tint(GRAIN, 0.35), layer=MAIN)
    c.text((x, 2.05), STRUT + "sand")
    c.arrow((x + 2.6, 3.6), (x + 2.6, 1.8), color=GREY, width=1.6)
    c.text((x, 3.02), STRUT + "water stays between", color=EDGE)
    c.text((x, 0.35), STRUT + "wetted all over: sinks")

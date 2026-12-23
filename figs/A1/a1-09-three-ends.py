"""A1, Chapter 9, fig:grv-three-ends. Chromate, a dye on the surface, and an electrode, before the end and after it."""

from _a1_09 import GREY, STRUT, WALL, W, floor_layer, glass, head, lines, page

from chb.figlib import FULL, figure

H = 3.05
COLOURS = (("#FEF3A0", "#F2C9A0", "#FFFFFF", "#D9A08A"), ("#E9F5A8", "#F1F5D0", "#FFFFFF", "#F5A9BC"), ("#E3EEFB", "#E3EEFB", "#FFFFFF", "#FFFFFF"))


@figure("a1-09-three-ends", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three pairs of glasses, before the end and after it. With chromate the liquid is yellow over a white solid, and then red-brown shows in it. With a dye the liquid is yellow-green over a white solid, and then the "
            "solid is pink. With a silver wire nothing changes to the eye, but the meter goes from low to high.")
def ends(c):
    page(c, FULL, H)
    s = W / 3
    head(c, [(i + 0.5) * s for i in range(3)], 7.35, ("a second colour", "a dye on the surface", "an electrode"))
    for i, (one, two, solid1, solid2) in enumerate(COLOURS):
        if i:
            c.segment((i * s, 0.2), (i * s, 7.5), color="light", width=0.8)
        for k, (liquid, solid) in enumerate(((one, solid1), (two, solid2))):
            x = (i + 0.28 + 0.44 * k) * s
            glass(c, x, 2.1, 1.6, 2.3, 0.75, liquid)
            floor_layer(c, x, 2.12, 1.57, 0.5, 3 + i, solid)
            c.text((x, 1.65), STRUT + ("before", "after")[k], color="mutedtext")
            if i == 2:
                c.segment((x, 2.95), (x, 5.35), color=GREY, width=2.6)
                c.rounded_rect(x - 0.72, 5.35, x + 0.72, 6.45, 0.1, fill="#E5E7EB", color=WALL, width=1.1)
                c.rounded_rect(x - 0.56, 5.6, x + 0.56, 6.2, 0.05, fill="#F0FDF4", color=WALL, width=0.6)
                c.text((x, 5.9), STRUT + ("low", "high")[k])
        lines(c, (i + 0.5) * s, 0.75, (("yellow, then red-brown", "in the liquid"), ("yellow-green, then pink", "on the solid"), ("the voltage makes", "a step"))[i], color="mutedtext")
    c.text((0.5 * s, 5.2), STRUT + "chromate in the flask", color="mutedtext")
    c.text((1.5 * s, 5.2), STRUT + "a dye in the flask", color="mutedtext")

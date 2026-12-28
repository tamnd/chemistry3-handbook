from _p8_03 import EDGE, GREY, MARK, PULL, STRUT, angle_in, body, cap, dot, floor, page, ray

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-look-here-first", size=(0.95 * FULL, 2.4), kind="drawing",
        alt="Two drops on a floor from the side. In each a dot marks the rim, an arrow goes along the floor into the water, and an arc "
            "turns up to the surface of the drop. The left angle is 50 degrees, the right one 130 degrees.")
def look_here_first(c):
    page(c, 0.95 * FULL, 2.4)
    y = 2.1
    for x, w, th, words in ((3.4, 4.6, 50, "a sharp angle"), (9.6, 2.7, 130, "a blunt angle")):
        floor(c, x - 2.9, x + 2.9, y)
        body(c, cap(x, y, w, th), width=1.5)
        p = (x - w / 2, y)
        ray(c, p, th, 2.0, color=EDGE, width=1.0)
        c.arrow(p, (p[0] + 1.75, y), color=PULL, width=1.8, layer=MARK)
        angle_in(c, p, th, r=0.8, color="ink", width=1.4, words=r"$\theta_\mathrm{c}$", gap=0.3)
        dot(c, p, r=0.1)
        c.text((p[0] - 0.12, y - 0.24), STRUT + "1", color="ink")
        c.text((p[0] + 1.55, y - 0.24), STRUT + "2", color=PULL)
        t = (p[0] + 2.0 * (0.643 if th == 50 else -0.643), y + 2.0 * 0.766)
        c.text((t[0] - 0.22, t[1] + 0.12), STRUT + "3", color=EDGE)
        c.text((x, 1.25), STRUT + words, color=GREY)
    c.text((6.4, 0.5), STRUT + "1 the rim \\quad 2 along the floor, into the water \\quad 3 up to the surface")

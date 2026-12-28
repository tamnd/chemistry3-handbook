"""T6, Chapter 13, section 6. The same lamp in two vessels."""

from _t6 import A, GREY, LINE, page, ring, says, tint, words
from _t6_13 import lamp

from chb.figlib import FILL, FULL, MAIN, figure

H = 2.75


@figure("t6-13-lamp-in-the-middle", size=(FULL, H), kind="drawing",
        alt="Two vessels seen from above. On the left a lamp stands in the middle of a wide dark pot, and only a thin ring around it is lit. On the right the same lamp is surrounded by a narrow gap with thin turns of tube, and all the liquid there is lit.")
def draw(c):
    page(c, FULL, H)
    c.circle((3.3, 3.75), 2.5, fill=tint(A, 0.55), color=LINE, width=1.8, layer=FILL)
    c.circle((3.3, 3.75), 0.67, fill="#F2B400", color=None, width=0, layer=MAIN)
    c.circle((3.3, 3.75), 0.55, fill="#ffffff", color=LINE, width=1.0, layer=MAIN)
    lamp(c, 3.3, 3.75, 0.32)
    words(c, 3.3, 5.35, "dark")
    words(c, 5.95, 5.3, ["a thin", "lit ring"], pos="right")
    c.path([(6.0, 5.1), (5.1, 4.75), (4.0, 4.0)], color=GREY, width=1.0)
    c.circle((10.4, 3.75), 0.92, fill="#F2B400", color=LINE, width=1.8, layer=FILL)
    c.circle((10.4, 3.75), 0.62, fill="#ffffff", color=LINE, width=1.4, layer=MAIN)
    lamp(c, 10.4, 3.75, 0.32)
    c.arrow((8.55, 4.52), (10.3, 4.52), color="ink", width=1.3)
    c.arrow((10.5, 2.98), (12.25, 2.98), color="ink", width=1.3)
    words(c, 8.9, 5.0, "in")
    words(c, 11.95, 2.55, "out")
    words(c, 3.3, 0.85, "a wide pot")
    words(c, 10.4, 0.85, "a narrow gap: all of it is lit")
    says(c, 13.35, 0.2, "model, not to scale")

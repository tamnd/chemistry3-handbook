from _p8 import ATTRACT, EDGE, GREY, STRUT, WATER, page, tint
from _p8_curve import arc

from chb.figlib import FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-look-here-first", size=(FULL, 2.4), kind="drawing",
        alt="A ball of liquid with a thin darker shell around it. An arrow from the middle to the old face is marked r, a short "
            "one across the shell is marked dr. Lines lead to the words new volume and new area.")
def look(c):
    page(c, FULL, 2.4)
    x, y, r, d = 3.6, 3.05, 2.05, 0.45
    c.circle((x, y), r + d, color=EDGE, width=1.6, fill=tint(WATER, 0.35), layer=FILL)
    c.circle((x, y), r, color=EDGE, width=1.0, fill=tint(WATER, 0.8), layer=FILL + 1)
    a, b = arc(x, y, r, 215, 216)[0], arc(x, y, r + d, 215, 216)[0]
    c.arrow((x, y), a, color=ATTRACT, width=1.6, layer=MARK)
    c.label((x - 0.75, y - 0.95), "r", color=ATTRACT)
    p, q = arc(x, y, r, 180, 181)[0], arc(x, y, r + d, 180, 181)[0]
    c.segment(p, q, color="ink", width=1.8, layer=MARK)
    c.label((q[0] - 0.42, y), r"\mathrm{d}r")
    del b
    s = arc(x, y, r + d / 2, 22, 23)[0]
    c.segment(s, (7.2, 4.4), color=GREY, width=0.6)
    c.text((7.2, 4.4), STRUT + r"the shell is new volume, $4\pi r^2\,\mathrm{d}r$", pos="right", gap=3)
    s = arc(x, y, r + d, -22, -21)[0]
    c.segment(s, (7.2, 1.75), color=GREY, width=0.6)
    c.text((7.2, 1.75), STRUT + "its outer face is larger than the", pos="right", gap=3)
    c.text((7.2, 1.3), STRUT + r"old one, by $8\pi r\,\mathrm{d}r$", pos="right", gap=3)

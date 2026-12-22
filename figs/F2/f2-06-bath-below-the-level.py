"""F2, Chapter 6, fig:bat-bath-below-the-level. The level of the bath and the level in the flask."""

from _f2_06 import BURNT, HOT, OIL, cross, dish, good, hung

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("f2-06-bath-below-the-level", size=(FULL * 0.85, 2.3), panels=2, kind="drawing",
        alt="Two flasks in an oil bath. On the left the oil stands as high as the liquid in the flask. On the right the oil is much higher, and a dry ring on the "
            "glass above the liquid has turned brown.")
def levels(a, b):
    for c, vol, up in ((a, 110, 4.9), (b, 45, 6.6)):
        c.view(-9, 9, -0.6, 12.6)
        dish(c, 0, 0, r=6.6, h=7.4, level=up, line=OIL)
        p = hung(c, (0, 1.0), 250, vol, neck=3.4)
        z = ch.glass.level(p.outline, vol) + 1.0
        if c is b:
            for s in (-1, 1):
                pts = [(s * r, 1.0 + h) for r, h in p.outline if z + 0.25 < 1.0 + h < up - 0.1]
                c.path(pts, width=3.2, color=BURNT)
            c.text((-6.2, 10.2), "dry and hot", gap=0, size="small", color=HOT)
            c.arrow((-5.2, 9.5), (-4.1, 5.8), width=0.8)
    good(a, (6.8, 10.6), 0.8)
    cross(b, (6.8, 10.6), 0.8)
    a.caption, b.caption = "level with the liquid", "too high"

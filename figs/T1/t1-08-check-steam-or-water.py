"""T1, Chapter 8, Section 3. One gram of steam or one gram of water, both of 100 degrees Celsius. The question, without the answer."""

from _t1 import GREY, WATER, page, tint, words
from _t1_08 import panel

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.2


@figure("t1-08-check-steam-or-water", size=(FULL, H), kind="drawing",
        alt="Two panels. Left one gram of steam of 100 degrees Celsius, drawn as molecules far apart. Right one gram of water of 100 degrees, drawn as a drop. Under each one an arrow leads to a surface of 37 degrees with a question mark.")
def way(c):
    page(c, FULL, H)
    for k, (name, x) in enumerate((("1 g of steam, 100 °C", 3.4), ("1 g of water, 100 °C", 10.05))):
        panel(c, x - 3.25, 0.15, x + 3.25, 5.4, name)
        c.path([(x - 2.6, 0.45), (x + 2.6, 0.45), (x + 2.6, 1.1), (x - 2.6, 1.1)], closed=True, width=1.0, fill=tint("#B45309", 0.8))
        words(c, x, 0.77, "a surface of 37 °C")
        c.arrow((x, 2.35), (x, 1.2), width=1.8)
        words(c, x + 0.3, 1.8, "how much heat?", pos="right")
        if k == 0:
            c.path([(x - 2.6, 2.6), (x + 2.6, 2.6), (x + 2.6, 4.7), (x - 2.6, 4.7)], closed=True, color=GREY, width=0.8, dash="dashed")
            for a, b, t in ((-2.1, 3.1, 0), (-1.2, 4.2, 80), (-0.2, 3.2, 200), (0.7, 4.25, 300), (1.4, 3.0, 40), (2.15, 4.1, 150)):
                pt.molecule(c, (x + a, b), "H2O", r=0.15, turn=t)
        else:
            import math
            pts = [(x + 0.75 * math.cos(a) * (1 - 0.0 * math.sin(a)), 3.3 + 0.75 * math.sin(a)) for a in [math.pi * i / 30 for i in range(-37, 8)]]
            c.path([*pts, (x, 4.65)], closed=True, color=WATER, width=1.2, fill=tint(WATER, 0.7))

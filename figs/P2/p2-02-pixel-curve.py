"""P2, Chapter 2, fig:sol-pixel-curve. The light that belongs to a number of a picture file, and the two numbers of the text."""

import math

from _p2_02 import MARK
from _p2_02_light import light

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

assert [round(light(v), 2) for v in (231, 139, 128)] == [0.80, 0.26, 0.22]
assert round(math.log10(light(231) / light(139)), 2) == 0.49


@figure("p2-02-pixel-curve", size=(FULL, 2.35), kind="graph",
        alt="The part of the greatest light against the number of a pixel from 0 to 255. The curve hangs below the straight "
            "line. The number 231 belongs to 0.80 of the light, 139 to 0.26, and 128 to 0.22 and not to one half.")
def pixel_curve(c):
    f = pl.Frame(c, (0, 262), (0, 1.05), box=(0, 0, 13.0, 6.0))
    f.axes("\\text{number in the picture file}", "\\text{light}", xticks=[0, 64, 128, 192, 255], yticks=[0, 0.5, 1],
           yticklabels=["0", "0.5", "1"])
    c.segment(f(0, 0), f(255, 1), color="muted", width=0.8, dash="dashed")
    f.curve(light, 0, 255, color="ink", width=1.3)
    for v, words in ((231, "white paper: 231 is 0.80"), (139, "blue glass: 139 is 0.26")):
        p = f(v, light(v))
        c.segment((p[0], f(0, 0)[1]), p, color=MARK, width=0.8)
        c.segment(p, (13.4, p[1]), color=MARK, width=0.8)
        c.circle(p, 0.15, color=None, fill=MARK)
        c.text((13.6, p[1]), words, pos="right", gap=0)
    c.text(f(100, 0.55), "if it were a line", pos="left", gap=0, color="muted")

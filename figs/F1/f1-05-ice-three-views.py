"""F1, Chapter 5, fig:are-ice-three-views. Ice from 260 K to 270 K: the block, the molecules, the product."""

import math

from _f1_05 import AREA, cp

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ICE = "#8FB8D6"


@figure("f1-05-ice-three-views", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of ice that gets ten kelvin warmer. What you see: a block of ice and a display that goes from 260 to 270 "
            "kelvin. What the particles do: six water molecules in a ring of the crystal, each with a full circle for its swing "
            "before and a wider dashed circle for its swing after. What the symbols say: 36.0 joules per kelvin times 10 kelvin is "
            "360 joules.")
def ice_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    x, y, a = 2.6, 3.6, 3.6
    see.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(ICE, 0.45), color="ink", width=0.9)
    see.polygon([(x, y + a), (x + a, y + a), (x + a + 1.3, y + a + 0.85), (x + 1.3, y + a + 0.85)], fill=tint(ICE, 0.75), color="ink", width=0.9)
    see.polygon([(x + a, y), (x + a + 1.3, y + 0.85), (x + a + 1.3, y + a + 0.85), (x + a, y + a)], fill=tint(ICE, 0.2), color="ink", width=0.9)
    see.segment((1.2, 3.6), (8.8, 3.6), color="muted", width=0.8)
    see.text((4.4, 5.4), "18.0 g", pos="center")
    see.text((5, 2.0), "from 260 K to 270 K", pos="center")
    for i in range(6):                                 # a ring of six molecules, as in the crystal
        turn = 60 * i + 30
        p = (5 + 2.75 * math.cos(math.radians(turn)), 5.75 + 2.75 * math.sin(math.radians(turn)))
        do.circle(p, 0.95, color=AREA, width=0.9)
        do.circle(p, 1.25, color=AREA, width=0.9, dash="dashed")
        ch.molecule(do, p, "H2O", r=0.5, turn=turn + 90 + 40 * (i % 2))
    do.text((5, 0.9), "they swing a little more", pos="center")
    assert round(10 * cp(260)) == 360
    symbols.label((5, 7.6), r"C_p\,\Delta T", pos="center")
    symbols.label((5, 5.3), r"36.0\,\frac{\mathrm{J}}{\mathrm{K}} \times 10\,\mathrm{K}", pos="center")
    symbols.label((5, 3.0), r"= 360\,\mathrm{J}", pos="center")

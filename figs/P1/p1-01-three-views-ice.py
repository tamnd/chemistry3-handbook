"""P1, Chapter 1, fig:ato-three-views-ice. A melting cube of ice in three views."""

import math

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


@figure("p1-01-three-views-ice", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three pictures of ice that melts. A cube of ice in a small pool of water. Below, water molecules: on the left "
            "six of them in an open ring, on the right a crowd with no order. The line H2O solid becomes H2O liquid.")
def three_views_ice(see, do, symbols):
    ch.three_views(see, do, symbols)
    c = see
    water, ice = tint("accent", 0.72), tint("accent", 0.9)
    c.path([(0.9, 2.0), (1.8, 1.5), (4.8, 1.35), (8.0, 1.5), (9.2, 2.05), (8.2, 2.6), (1.7, 2.6)], closed=True, fill=water,
           width=0.7)
    c.path([(2.6, 2.1), (6.4, 2.1), (6.4, 5.4), (2.6, 5.4)], closed=True, fill=ice, width=0.9)
    c.path([(2.6, 5.4), (3.7, 6.3), (7.5, 6.3), (6.4, 5.4)], closed=True, fill="white", width=0.9)
    c.path([(6.4, 2.1), (7.5, 3.0), (7.5, 6.3), (6.4, 5.4)], closed=True, fill=tint("accent", 0.82), width=0.9)
    for p, q in (((3.2, 3.0), (3.7, 4.0)), ((5.2, 2.9), (5.6, 3.6)), ((4.3, 4.3), (4.6, 4.9))):
        c.segment(p, q, color="muted", width=0.6)
    c.text((5, 7.4), "a cube of ice melts")
    c = do
    for k in range(6):
        a = math.radians(60 * k + 30)
        ch.molecule(c, (2.45 + 1.62 * math.cos(a), 4.0 + 1.62 * math.sin(a)), "H2O", r=0.42, turn=60 * k + 120)
    for (x, y), t in zip(((6.2, 2.1), (7.6, 2.3), (9.0, 2.0), (6.7, 3.5), (8.1, 3.7), (9.1, 4.8), (6.2, 4.9), (7.5, 5.2)),
                         (20, 140, 250, 80, 200, 310, 170, 45)):
        ch.molecule(c, (x, y), "H2O", r=0.42, turn=t)
    c.text((2.45, 7.0), "in the ice")
    c.text((7.6, 7.0), "in the water")
    c = symbols
    c.label((5, 5.6), ch.tex("H2O", "s"), pos="center")
    c.arrow((5, 5.0), (5, 3.7))
    c.label((5, 3.0), ch.tex("H2O", "l"), pos="center")

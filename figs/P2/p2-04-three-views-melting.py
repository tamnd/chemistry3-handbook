"""P2, Chapter 4, fig:why-three-views-melting. Ice melts, in three views. The same 14 molecules before and after."""

import math
import random

from _p2_04 import DH_FUS, R_OXYGEN, STEP, WATER, cube, hydrogens, in_the_net, sites

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import particles as pt


@figure("p2-04-three-views-melting", size=(FULL, 2.75), panels=3, kind="three-views",
        alt="Three views of melting. What you see: an ice cube above, a puddle below. What the particles do: 14 water "
            "molecules in a net of hexagons above, the same 14 molecules close together with no order below. What the "
            "symbols say: H2O solid goes to H2O liquid, and the energy goes up by 6.0 kilojoules for each mole.")
def three_views_melting(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    cube(see, 3.5, 6.1, 2.4)
    see.arrow((5, 5.35), (5, 4.4), color="muted")
    cube(see, 3.7, 2.2, 2.2, 1.0)

    places = sites()
    w = STEP * math.sqrt(3) / 2
    for (x, y), a in zip(places, hydrogens(places), strict=True):
        in_the_net(do, (5 - 2 * w + x, 7.6 + y), a)
    do.arrow((5, 5.35), (5, 4.6), color="muted")
    rnd = random.Random(5)
    spots, _top = pt.pour([0.66] * 14, 0.3, 9.7, 0.3, seed=9, filled=0.7)
    assert len(spots) == 14
    for p in spots:
        ch.molecule(do, p, "H2O", r=R_OXYGEN, turn=rnd.uniform(0, 360))

    s = symbols
    s.label((5, 9.0), r"\mathrm{H_2O(s)} \rightarrow \mathrm{H_2O(l)}", pos="center")
    lo, hi = 2.4, 6.2
    s.segment((1.0, lo), (4.6, lo), color=WATER, width=1.6)
    s.segment((5.4, hi), (9.0, hi), color=WATER, width=1.6)
    s.text((2.8, lo - 0.7), "ice")
    s.text((7.2, hi + 0.7), "water")
    s.helper((4.6, lo), (7.2, lo))
    s.arrow((7.2, lo), (7.2, hi), color="accent", width=1.1)
    s.label((6.9, (lo + hi) / 2), rf"+{DH_FUS / 1000:.1f}", pos="left", color="accent")
    s.text((5, 0.6), "kJ for each mole", color="accent")

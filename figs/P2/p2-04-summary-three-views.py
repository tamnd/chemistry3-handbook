"""P2, Chapter 4, fig:why-summary. Ice melts in a warm room, in three views; the symbols are the entropies at 25 °C."""

import random

from _p2_04 import DH_FUS, R_OXYGEN, S_MELT, STEP, SURR, T0, WATER, cube, hydrogens, in_the_net, sites

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import particles as pt

ROOM = -DH_FUS / T0
assert (f"{S_MELT:.2f}", f"{ROOM:.2f}", f"{S_MELT + ROOM:.2f}") == ("21.99", "-20.15", "1.84")


@figure("p2-04-summary-three-views", size=(FULL, 2.75), panels=3, kind="three-views",
        alt="Three views of ice that melts in a warm room. What you see: an ice cube in a puddle, and heat from the room. What the "
            "particles do: ten molecules in a net of ice above, ten molecules of water below with no fixed places. What the "
            "symbols say: the ice gains 21.99, the room loses 20.15, and 1.84 joules per kelvin are left.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    see.text((5, 9.3), "a room at 25 °C", color="muted")
    cube(see, 3.6, 3.2, 3.0, 0.3)
    for a, b in (((0.8, 6.9), (2.9, 5.6)), ((9.2, 6.9), (7.6, 5.6)), ((0.6, 3.9), (2.4, 3.9))):
        see.arrow(a, b, color=SURR, width=1.6)
    see.text((5, 7.5), "heat", color=SURR)

    places = sites(2)
    for (x, y), a in zip(places, hydrogens(places), strict=True):
        in_the_net(do, (5 - STEP * 3 ** 0.5 / 2 + x, 7.6 + y), a)
    do.arrow((5, 5.2), (5, 4.2), color="muted")
    rnd = random.Random(4)
    spots, _top = pt.pour([0.66] * 10, 0.3, 9.7, 0.4, seed=6, filled=0.75)
    for p in spots:
        ch.molecule(do, p, "H2O", r=R_OXYGEN, turn=rnd.uniform(0, 360))

    s, k, base = symbols, 5.0 / S_MELT, 2.0
    top = base + k * S_MELT
    s.segment((0.6, base), (9.4, base), width=0.8)
    for x, lo, hi, colour, word in ((1.9, base, top, "accent", "+21.99"), (5.0, top, top + k * ROOM, SURR, "−20.15"),
                                    (8.1, base, top + k * ROOM, "ink", "+1.84")):
        s.polygon([(x - 0.85, lo), (x + 0.85, lo), (x + 0.85, hi), (x - 0.85, hi)], fill=tint(colour, 0.5), color=colour, width=0.8)
        s.text((x, max(lo, hi) + 0.5), word, pos="center", color=colour)
    s.arrow((1.9, base + 0.4), (1.9, top - 0.4), color="accent", width=1.1)
    s.arrow((5.0, top - 0.4), (5.0, top + k * ROOM + 0.4), color=SURR, width=1.1)
    s.helper((2.75, top), (4.15, top))
    s.helper((5.85, top + k * ROOM), (7.25, top + k * ROOM))
    for x, word in ((1.9, "ice"), (5.0, "room"), (8.1, "total")):
        s.text((x, base - 0.55), word, pos="center")
    s.text((5, 9.2), "entropy in J/K", color="muted")
    s.text((5, 0.45), "for one mole", color="muted")
    see.text((5, 1.2), "it melts by itself", color=WATER)

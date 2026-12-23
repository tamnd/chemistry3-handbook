"""P3, Chapter 11, fig:osm-pure-ice. The frame of ice takes water and no ions."""

import random

from _p3_11 import BRINE, ICE, SALT_WATER, frame_of_ice, ion, page, places, rect, tint, water, words

from chb.figlib import WIDE, figure


@figure("p3-11-why-ice-is-pure", size=(WIDE, 2.8), aspect="auto", kind="particles",
        alt="On the left a frame of six-cornered rooms with a water molecule at each corner, which is ice. On the right a crowd of water molecules without order, and among them violet positive and green negative ions. No ion is in the frame.")
def pure(c):
    page(c, WIDE, 2.8)
    rect(c, 0.1, 0.25, 5.05, 6.2, tint(ICE, 0.9), None)
    rect(c, 5.05, 0.25, 10.55, 6.2, SALT_WATER, None)
    corners = frame_of_ice(c, 0.5, 0.6, 4, 5, a=0.62, r=0.15)
    ions = [(6.2, 5.4, 1), (7.6, 4.4, 0), (9.5, 5.3, 1), (6.6, 2.9, 0), (8.6, 3.0, 1), (5.95, 1.1, 1), (7.7, 1.3, 0), (9.6, 1.7, 0)]
    for x, y, plus in ions:
        ion(c, x, y, 0.3, plus)
    near = [(x, y) for x, y in corners if x > 4.2]
    rng = random.Random(3)
    for x, y in places(62, (5.45, 0.5, 10.3, 5.95), 0.45, seed=9, keep=lambda x, y: all((x - u) ** 2 + (y - v) ** 2 > 0.55 ** 2 for u, v, _ in ions) and all((x - u) ** 2 + (y - v) ** 2 > 0.45 ** 2 for u, v in near)):
        water(c, x, y, 0.15, rng.uniform(0, 360))
    words(c, 2.6, 6.6, "ice: only water", ICE)
    words(c, 7.8, 6.6, "salt water: the ions stay here", BRINE)

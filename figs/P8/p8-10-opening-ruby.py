"""P8, Chapter 10, fig:stl-opening. A bottle of ruby water in a beam of light."""

import math
import random

from _p8_10 import BACK, FILL, GOLD, crowd, grains, page, tint, words

from chb.figlib import figure


@figure("p8-10-opening-ruby", size=(5.3, 2.75), kind="drawing",
     alt="A bottle with a red liquid stands on a table. A lamp sends a beam from the left through it. In the liquid the beam is a bright path. A round lens beside the bottle shows small grains of gold far apart in the red.")
def opening_ruby(c):
    page(c, 5.3, 2.75)
    RUBY = "#B4233C"
    c.segment((0.6, 0.9), (12.9, 0.9), color="ink", width=1.4)
    c.polygon([(5.0, 0.95), (7.8, 0.95), (7.8, 3.9), (5.0, 3.9)], fill=tint(RUBY, 0.5), color=None, width=0, layer=BACK)
    c.path([(5.0, 4.4), (5.0, 0.95), (7.8, 0.95), (7.8, 4.4), (7.0, 5.1), (7.0, 5.7), (5.8, 5.7), (5.8, 5.1), (5.0, 4.4)], color="ink", width=1.6)
    c.polygon([(5.7, 5.65), (7.1, 5.65), (6.95, 6.3), (5.85, 6.3)], fill=tint("#8B5E34", 0.45), color="#8B5E34", width=1.0)
    c.polygon([(2.15, 2.75), (5.0, 2.5), (5.0, 2.95), (2.15, 2.7)], fill=tint("#F5C542", 0.45), color=None, width=0, layer=BACK)
    c.polygon([(5.0, 2.5), (7.8, 2.3), (7.8, 3.15), (5.0, 2.95)], fill=tint("#F59E0B", 0.6), color=None, width=0, layer=FILL)
    c.polygon([(1.0, 2.35), (1.8, 2.35), (2.15, 2.6), (2.15, 2.85), (1.8, 3.1), (1.0, 3.1)], fill=tint("ink", 0.8), color="ink", width=1.1)
    c.segment((1.4, 2.35), (1.4, 0.95), color="ink", width=1.4)
    words(c, 1.5, 3.5, "lamp")
    words(c, 3.45, 3.35, "a beam")
    rng = random.Random(3)
    c.circle((10.7, 3.7), 1.55, fill=tint(RUBY, 0.72), color="ink", width=1.3, layer=BACK)
    spots = [p for p in crowd(rng, 40, 9.3, 12.1, 2.3, 5.1, apart=0.36) if math.hypot(p[0] - 10.7, p[1] - 3.7) < 1.38]
    grains(c, spots, 0.07, GOLD, 0.3)
    c.segment((7.1, 2.75), (9.2, 3.3), color="muted", width=0.8)
    c.segment((7.1, 2.75), (9.9, 5.02), color="muted", width=0.8)
    words(c, 10.7, 1.75, "grains of gold,", colour="ink")
    words(c, 10.7, 1.33, "far too small to see", colour="ink")
    words(c, 6.4, 0.45, "The path in the red liquid is bright.")

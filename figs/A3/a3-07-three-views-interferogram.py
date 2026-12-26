"""A3, Chapter 7, fig:ift-three-views. A mirror, two waves that meet, and one point of a curve."""

import numpy as np
from _a3_07 import BEAM, ONE, TWO, WRONG, curve, frame, line, mirror, page, panel, say
from chb.figlib import FULL, figure


@figure("a3-07-three-views-interferogram", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a mirror on rails that has gone back a little. The light: two waves, one late by half a wave, with a flat line as their sum. "
            "The curve: one point at the bottom of a wave.")
def three_views(c):
    page(c, FULL, 2.7)
    for x0, x1, words in ((0.1, 4.0, "what you see"), (4.2, 9.2, "the light"), (9.4, 13.35, "the curve")):
        panel(c, x0, 0.1, x1, 6.75)
        say(c, (x0 + x1) / 2, 6.35, words, hue="muted")
    c.segment((0.5, 3.6), (2.55, 3.6), color=BEAM, width=1.4)
    c.segment((2.0, 2.5), (2.0, 4.7), color="muted", width=0.9, dash="dashed")
    mirror(c, 2.55, 3.6, 2.0, rails=1.1)
    c.arrow((2.0, 5.1), (2.55, 5.1), color="ink", width=1.1)
    say(c, 2.05, 5.6, "a quarter of a wave")
    say(c, 2.05, 1.5, "the mirror")
    say(c, 2.05, 1.05, "has gone back")
    for y, shift, hue in ((5.0, 0.0, ONE), (3.55, 0.5, TWO)):
        g = frame(c, (0, 2), (-1, 1), (4.5, y - 0.45, 8.9, y + 0.45))
        curve(c, g, lambda t, s=shift: np.cos(2 * np.pi * (t - s)), hue, 1.6)
    say(c, 6.7, 2.7, "together")
    c.segment((4.5, 2.1), (8.9, 2.1), color="ink", width=1.8)
    say(c, 6.7, 1.5, "one way is longer")
    say(c, 6.7, 1.05, "by half a wave")
    g = frame(c, (0, 1.0), (0, 1), (9.75, 2.4, 13.0, 5.2))
    line(c, g, 0, 0, 1, 0, hue="ink")
    curve(c, g, lambda t: (1 + np.cos(4 * np.pi * t)) / 2, "muted", 1.0)
    curve(c, g, lambda t: (1 + np.cos(4 * np.pi * t)) / 2, "ink", 1.8, hi=0.25)
    c.circle(tuple(g(0.25, 0)), 0.13, fill=WRONG, color=WRONG)
    say(c, 11.37, 1.5, "one point:")
    say(c, 11.37, 1.05, "dark")

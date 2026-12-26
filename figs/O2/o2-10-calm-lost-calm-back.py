"""O2, Chapter 10, fig:dir-calm-lost. The energy over two passes, with the ion in the valley. The heights are for the eye."""

from _o2 import page
from _o2_10 import CENTRE, IN, Ring, arenium, axes, say, smooth

from chb.figlib import FULL, figure

H = 2.9


@figure("o2-10-calm-lost-calm-back", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="An energy curve with two hills. It starts at the ring, climbs over a high first hill, goes down into a valley with the ion, over a low second hill, and ends lower than the start at the ring with E.")
def calm(c):
    page(c, FULL, H)
    axes(c, 0.5, 0.75, 13.2, 7.1)
    pts = smooth([(1.0, 2.0), (2.7, 2.0), (5.4, 5.9), (7.5, 4.15), (8.9, 4.75), (11.0, 1.45), (12.8, 1.45)])
    c.curve(pts, color=CENTRE, width=1.6)
    Ring(c, 1.75, 3.05, 0.5)
    say(c, 1.75, 1.6, "a calm ring")
    arenium(c, 7.55, 2.55, 1, 1, b=0.5)
    say(c, 7.5, 1.1, "the ion")
    r = Ring(c, 11.9, 2.6, 0.5)
    r.guest(1, "E", IN)
    say(c, 11.9, 1.08, "calm again")
    say(c, 5.4, 6.25, "the first pass: the calm is lost")
    say(c, 9.0, 5.1, "the second pass is low", pos="right")

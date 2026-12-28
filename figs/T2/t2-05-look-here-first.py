"""T2, Chapter 5, fig:cnv-look-here-first. All the difference lies across a thin still layer."""

from _t2 import GREY, HEAT, STILL, WATER, flux, hatch, words
from _t2_05 import BACK, page, rect

from chb.figlib import FULL, figure


@figure("t2-05-look-here-first", size=(FULL, 2.5), kind="drawing",
        alt="A hatched wall on the left, a thin ochre stripe beside it and wide water. The line of the temperature is flat in the wall, "
            "falls through the thin stripe and is flat in the water. A wavy arrow crosses the stripe.")
def views(c):
    page(c, FULL, 2.5)
    lo, hi = 0.75, 5.0
    rect(c, 5.0, lo, 13.0, hi, colour=None, fill=WATER, k=0.86, width=0, layer=BACK)
    rect(c, 1.2, lo, 4.0, hi, colour=None, fill=GREY, k=0.75, width=0, layer=BACK)
    hatch(c, 4.0, lo, 5.0, hi)
    c.path([(1.2, 4.3), (4.0, 4.3), (5.0, 2.0), (13.0, 2.0)], color=HEAT, width=2.6)
    c.segment((4.0, lo), (4.0, hi), color="ink", width=1.2)
    flux(c, (2.0, 1.35), (7.4, 1.35), "heat", width=1.6)
    words(c, 2.6, 4.68, "the wall is warm", colour=HEAT)
    words(c, 9.2, 2.45, "the water has one temperature", colour=HEAT)
    words(c, 9.2, 4.1, ["eddies carry the heat away,", "so nothing piles up here"])
    words(c, 4.5, 5.75, "a thin still layer: all the difference is here", colour=STILL)
    c.arrow((4.5, 5.5), (4.5, 5.08), color=STILL, width=1.0)
    c.arrow((4.0, 0.5), (5.0, 0.5), color="ink", width=0.7, both=True)
    c.text((5.2, 0.45), r"$\delta$", pos="right")

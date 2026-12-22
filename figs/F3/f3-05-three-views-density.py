"""F3, Chapter 5, fig:bud-three-views-density. The measurement, the water particles and the formula."""

from random import Random

from _f3_04 import kitchen_scale
from _f3_05 import MEAN, READ, SPREAD, cup, syringe

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f3-05-three-views-density", size=(FULL, 2.4), panels=3, cols=3, kind="three-views",
        alt="Three pictures of the same measurement. What you see: a syringe over a cup on a kitchen scale with the display 50.7 "
            "grams. What the particles do: twelve dots close together, marked cold, and twelve dots further apart, marked warm. What "
            "the symbols say: the density is D over V times a factor for the air, one for the scale, one for the marks and one for "
            "the temperature.")
def three_views_density(cs):
    see, crowd, says = ch.three_views(*cs)
    top = kitchen_scale(see, 5, 0.6, "50.7 g", w=7.0)
    cup(see, 5, top + 0.05, 3.2, 2.6, 0.6)
    syringe(see, 5, 5.5, -1, 0, k=0.42)
    _r = Random(3)
    for x, step, words in ((0.9, 0.95, "cold"), (5.4, 1.2, "warm")):
        for i in range(4):
            for j in range(3):
                shift = (step * _r.uniform(-0.17, 0.17), step * _r.uniform(-0.17, 0.17))
                crowd.point((x + step * j + 0.25 * step * (i % 2) + shift[0], 3.0 + 0.95 * step * i + shift[1]), color=READ, r=3.4)
        crowd.text((x + step * 1.1, 1.6), words, pos="center")
    says.label((5.0, 7.4), r"\rho = \frac{D}{V}\,k_\mathrm{air}\cdots", pos="center")
    for y, words, colour in ((5.2, "the scale", READ), (4.1, "the marks", READ), (3.0, "the hand", READ), (1.9, "the temperature", MEAN)):
        says.text((5.0, y), words, pos="center", color=colour)
    says.path([(1.2, 1.3), (1.2, 5.8)], color=SPREAD, width=1.0)

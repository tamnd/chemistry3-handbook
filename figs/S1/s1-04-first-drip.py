"""S1, Chapter 4, fig:wet-first-drip. The five tests of the story after their last spoon. Four drip, and the plastic does not."""

from _s1 import WATER, WATER_EDGE, Art, page, spline, strip, towel
from _s1_04 import STORY, test

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-first-drip", size=(FULL, 3.5), kind="apparatus",
        alt="Five numbered pictures, each with a sieve on a yellow bowl. Violet cotton, pink wool, white kitchen paper and lined writing paper lie in the first four sieves, and drops fall from them into the bowl. In the fifth sieve lies a red plastic sheet with a puddle on top. No drop falls from it, and its bowl is empty.")
def first_drip(c):
    page(c, FULL, 3.5)
    places = [*strip(c, 3, FULL, 1.72, y0=4.45), *strip(c, 2, FULL, 1.72, first=4)]
    for (x0, y0, x1, _), (_, m, _) in zip(places, STORY, strict=True):
        a = Art(c, ((x0 + x1) / 2 - 0.45, y0 + 0.62), 1.1)
        towel(a, 1.35)
        drips = 0 if m == "plastic" else 3
        test(a, m, drips, 0.22 if drips else 0)
        if not drips:                                       # the water stays on top of the sheet
            a.shape(spline([(-0.5, 1.2), (-0.3, 1.31), (0.2, 1.32), (0.5, 1.22), (0.25, 1.12), (-0.3, 1.1)]), WATER, WATER_EDGE, 1.0)

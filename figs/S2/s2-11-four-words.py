"""S2, Chapter 11, fig:jrn-four-words. The four words, one picture for each."""

from _s2 import away, card, page, pool, rim, the_sun
from _s2_11 import can, cup, flake, ice, way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-four-words", size=(FULL, 1.7), kind="drawing",
        alt="Four cards. Melt: a block of ice stands in its water. Freeze: a cup of water, an arrow and a block of ice with a star of snow. Evaporate: a "
            "small puddle under the Sun, and dashed arrows go up from it. Condense: a cold can with many drops on it.")
def four_words(c):
    page(c, FULL, 1.7)
    w = (13.35 - 0.75) / 4
    at = []
    for k, word in enumerate(("melt", "freeze", "evaporate", "condense")):
        at.append(card(c, 0.05 + k * (w + 0.25), 0.05, 0.05 + k * (w + 0.25) + w, 2.54 * 1.7 - 0.05, word))
    a = at[0]
    pool(a.sub((0, 0.4)), rim(1.2))
    ice(a.sub((0, 0.45)), 0.7, 1.15)
    a = at[1]
    cup(a.sub((-0.75, 0.3), 0.72), 0.7)
    way(c, [a.T((-0.18, 0.85))[0], a.T((0.22, 0.85))[0]], head=0.15, width=3.0)
    ice(a.sub((0.82, 0.3), 0.72), 0.62, 1.1)
    flake(a.sub((0.82, 1.75), 0.38))
    a = at[2]
    pool(a.sub((-0.1, 0.45)), rim(1.0))
    the_sun(a.sub((0.85, 2.0), 0.42))
    for x in (-0.75, -0.15, 0.45):
        away(a, (x, 0.75), 0.95)
    can(at[3].sub((0, 0.2), 1.05))

"""T2, Chapter 5, fig:cnv-opening-two-pots. A pot of 1 L and a pot of 1000 L at the same scale, with a person beside them."""

from _t2 import HEAT, flux, words
from _t2_05 import WIDE, page, person, tank, tint

from chb.figlib import FULL, figure


@figure("t2-05-opening-two-pots", size=(FULL, 2.7), kind="drawing",
        alt="A tiny pot, a person and a pot that reaches to the chest of the person. Below the large pot stand many arrows of heat, and "
            "below the small one there is a single short arrow.")
def views(c):
    page(c, FULL, 2.7)
    k = 2.55 / 108.4                                               # cm on the page for 1 cm in the kitchen
    w = k * WIDE
    big = 10 * w
    c.segment((0.4, 2.1), (13.0, 2.1), color="ink", width=1.0)
    tank(c, 1.7, 2.1, w, full=0.85, colour="#C2703D", stirrer=False, width=0.8)
    person(c, 5.6, 2.1, k * 172)
    tank(c, 8.3, 2.1, big, full=0.85, colour="#C2703D", stirrer=False, width=1.8)
    for i in range(10):
        flux(c, (8.3 + big * (i + 0.5) / 10, 1.4), (8.3 + big * (i + 0.5) / 10, 2.02), "heat", width=1.0)
    flux(c, (1.7 + w / 2, 1.4), (1.7 + w / 2, 2.02), "heat", width=0.6, colour=tint(HEAT, 0.35))
    words(c, 1.83, 0.95, "6 W for each cm²", colour=HEAT)
    words(c, 9.58, 0.95, "60 W for each cm²", colour=HEAT)
    words(c, 1.83, 3.35, ["1 L", "11 cm wide"])
    words(c, 9.58, 5.75, ["1000 L", "1.1 m wide"])
    words(c, 5.6, 0.95, "a person", colour="mutedtext")
    # the small pot, seen through a lens
    c.circle((1.83, 5.2), 1.12, color="mutedtext", width=0.8, fill="white")
    tank(c, 1.29, 4.62, 1.08, full=0.85, colour="#C2703D", stirrer=False, width=1.6)
    c.segment((1.83, 4.08), (1.83, 3.85), color="mutedtext", width=0.6, dash="dashed")
    words(c, 1.83, 6.62, "the small pot, larger", colour="mutedtext")

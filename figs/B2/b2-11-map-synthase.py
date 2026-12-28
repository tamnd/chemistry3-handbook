"""B2, Chapter 11, fig:mtc-map. The map of metabolism with the street of ATP synthase in colour."""

from _b2_11 import LABEL, Map, page, say
from chb.figlib import FULL, figure

H = 3.5


@figure("b2-11-map-synthase", size=(FULL, H), kind="map",
        alt="The map of metabolism. The street from the crowd of hydrogen ions outside over ATP synthase to ATP is in strong colour, with the mark "
            "of the reader at ATP synthase. A side street goes from the crowd straight to the word heat. The streets of the earlier chapters are "
            "thin and dark, and those of later chapters are pale.")
def draw(c):
    page(c, FULL, H)
    Map(c, lit=("synthase",), seen=tuple(range(1, 11)), here="synthase")
    c.arrow((11.2, 1.75), (12.15, 1.75), color=LABEL, width=1.9, dash="dashed")
    c.rounded_rect(12.22, 1.49, 13.22, 2.01, 0.12, color=LABEL, fill="white", width=1.3)
    say(c, 12.72, 1.75, "heat", color=LABEL)

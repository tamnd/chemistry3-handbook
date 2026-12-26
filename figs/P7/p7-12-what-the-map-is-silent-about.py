"""P7, Chapter 12, fig:pou-what-the-map-is-silent-about. What goes in, what comes out, and three questions without an answer."""

from _p7 import OXIDIZED, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-12-what-the-map-is-silent-about", size=(FULL, 2.7), kind="map",
        alt="Boxes. Energies of the forms, the amount dissolved, pH and potential go into the map. Out of it comes one answer: which form is stable. Three dashed arrows go from the map to "
            "questions without an answer: how fast, with which other ions, does the solid stick.")
def silent(c):
    page(c, FULL, 2.7)
    m = box(c, 6.0, 4.3, 2.4, 1.3, ["the map of", "one metal"], colour=OXIDIZED, strong=True)
    for y, t in ((6.0, "energies of the forms"), (4.87, "amount dissolved"), (3.73, "pH of the water"), (2.6, "potential")):
        box(c, 2.15, y, 3.9, 0.75, t)
        c.arrow((4.15, y), (4.72, 4.3 + 0.28 * (y - 4.3)), width=0.9)
    link(c, m, box(c, 11.1, 4.3, 3.7, 1.0, ["which form is stable:", "yes or no"], strong=True))
    for x, t in ((4.6, "how fast?"), (8.0, "with which other ions?"), (11.6, "does the solid stick?")):
        link(c, m, box(c, x, 0.75, 2.2 if x < 5 else 3.4, 0.75, t), dash="dashed")
    c.text((9.6, 2.45), "no answer", pos="right", color="mutedtext")

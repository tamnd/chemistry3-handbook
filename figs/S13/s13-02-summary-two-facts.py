"""S13, Chapter 2, fig:foi-two-facts. Two facts, what each one shows, and the atom that follows."""

from _s13 import page
from _s13_tags import box, link

from chb.figlib import FULL, figure

A, B, D = "#4B5563", "#B45309", "#0F6868"


@figure("s13-02-summary-two-facts", size=(FULL, 1.55), kind="map",
        alt="Two rows of boxes that lead to one. Almost all go through, so almost all of the atom is no obstacle. A few come back, so the "
            "plus and the mass sit in one small place. Both lead to the nucleus.")
def two_facts(c):
    page(c, FULL, 1.55)
    for y, one, two, colour in ((2.9, "almost all go through", "most of the atom: no obstacle", A), (1.0, "a few come back", "plus and mass: one small place", B)):
        one = box(c, 2.05, y, 3.8, 0.85, one, colour)
        two = box(c, 7.05, y, 5.2, 0.85, two, colour)
        link(c, one, two, colour=colour)
        link(c, two, (12.1, 1.95, 2.2, 0.9), colour=colour)
    box(c, 12.1, 1.95, 2.2, 0.9, "a nucleus", D)

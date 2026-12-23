"""S13, Chapter 3, fig:zed-summary. Three counts and the question that each of them answers."""

from _s13 import page
from _s13_tags import INKS, box, link

from chb.figlib import FULL, figure


@figure("s13-03-summary-which-number", size=(FULL, 1.9), kind="map",
        alt=("Three boxes above and three below, with arrows. The protons give the name of the element. Protons and neutrons "
             "together give the mass number, and so which isotope it is. Protons minus electrons give the charge: atom or ion."))
def which(c):
    page(c, FULL, 1.9)
    for x, counts, answer, ask, ink in ((2.3, "protons", "the name", "Which element?", INKS[3]), (6.73, "protons + neutrons", "the mass number", "Which isotope?", INKS[4]),
                                        (11.16, "protons − electrons", "the charge", "Atom or ion?", INKS[2])):
        a = box(c, x, 4.0, 4.0, 0.85, counts, colour=ink)
        b = box(c, x, 2.0, 4.0, 0.85, answer, colour=ink, strong=True)
        link(c, a, b)
        c.text((x, 0.85), ask, pos="center", color="mutedtext")

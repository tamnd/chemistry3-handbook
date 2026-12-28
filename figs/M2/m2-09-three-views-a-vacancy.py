"""One missing ion in three views: a yellow crystal, the empty place with an electron in it, and its sign."""

from _m2_vac import *

S = 0.78


@figure("m2-09-three-views-a-vacancy", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a yellow cube of salt. For the ions: a layer of sodium and chloride ions with one empty chloride place, a dashed ring, and an electron in it. On paper: the sign V with the lower index Cl and a cross, which says that an ion is missing, at the place of a chloride ion, with no additional charge.")
def views(c):
    page(c, FULL, 2.3)
    for x, t in ((2.0, "for the eye"), (6.6, "for the ions"), (11.3, "on paper")):
        words(c, x, 5.45, t, colour="mutedtext")
    for x in (3.95, 9.2):
        c.segment((x, 0.5), (x, 5.5), color="#D5D9DE", width=0.8)
    salt_cube(c, 0.85, 1.35, 1.9, "#CA8A04", 0.5)
    at = layer(c, 6.6 - 2 * S, 1.2, 5, 5, S, faults={(2, 1): None})
    electron(c, *at(2, 1))
    c.text((11.3, 3.6), r"$\mathrm{V_{Cl}^{\times}}$", size="Huge")
    lines(c, 11.3, 2.35, ("an ion is missing,", "at the place of a chloride,", "and the charge is right"), line=0.46)
    note(c, 13.45, 0.2, "ideal crystal, invented colour")

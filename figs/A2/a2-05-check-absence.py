"""A2, Chapter 5, fig:ifr-check-absence. A measured curve without a name, and four suspects. The name of the record stands in the solutions."""

from _a2_05 import FULL, WIDTH, Curve, benzene, formula, page, record, text

from chb.figlib import figure

H = 3.3
DATA = record("phenol-diester-375606")


@figure("a2-05-check-absence", size=(FULL, H), kind="spectrum",
        alt="A measured curve from 4000 to 600. It is flat above 3100, has small valleys near 3000, a deep one near 1760 and many below 1500. Under it stand four small formulas: an acid, an amide, an ester of a phenol, and a ketone with an O-H on its ring.")
def absence(c):
    page(c, FULL, H)
    Curve(c, (0.3, WIDTH - 0.3, 4.2, 8.2), DATA, 4000, 600, (4000, 3500, 3000, 2500, 2000, 1500, 1000), "wavenumber in cm$^{-1}$")
    y, u = 1.75, 0.48
    r = 0.866
    for x, kind, name in ((1.2, "acid", "acid"), (4.5, "amide", "amide"), (7.7, "ester", "ester of a phenol"), (11.4, "ketone", "ketone with O-H")):
        benzene(c, (x, y), unit=u)
        a = (r, 0.5)                                                         # the atom of the ring at the upper right
        if kind == "ester":
            formula(c, (x, y), [a, (2 * r, 1.0, "O"), (3 * r, 0.5), (3 * r, -0.5, "O"), (4 * r, 1.0)], [(0, 1), (1, 2), (2, 3, 2), (2, 4)], unit=u)
        else:
            end = {"acid": (3 * r, 0.5, "OH", 0.3), "amide": (3 * r, 0.5, "NH$_2$", 0.42), "ketone": (3 * r, 0.5)}[kind]
            formula(c, (x, y), [a, (2 * r, 1.0), (2 * r, 2.0, "O"), end], [(0, 1), (1, 2, 2), (1, 3)], unit=u)
        if kind == "ketone":
            formula(c, (x, y), [(-r, -0.5), (-2 * r, -1.0, "HO", 0.32)], [(0, 1)], unit=u)
        text(c, x + 0.35, 0.55, name)

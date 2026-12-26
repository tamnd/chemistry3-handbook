"""B2, Chapter 12: the atoms of one carbon."""

from _b2_12 import arrow, ch2o, co2, o2, page, water, words

from chb.figlib import FULL, figure

H = 1.3


@figure("b2-12-books-of-a-leaf", size=(FULL, H), aspect="auto", kind="particles",
        alt="One molecule of carbon dioxide and two of water on the left, whose oxygen atoms have a ring. On the right a unit CH2O, one molecule of oxygen in which both "
            "atoms have a ring, and one new water whose oxygen atom has no ring.")
def books(c):
    page(c, FULL, H)
    y = 1.9
    co2(c, 1.1, y)
    words(c, 2.3, y, "+")
    water(c, 3.2, y, True)
    water(c, 4.7, y, True)
    arrow(c, (5.75, y), (7.15, y), width=1.4)
    words(c, 6.42, y + 0.32, "light")
    ch2o(c, 8.0, y - 0.05)
    words(c, 9.0, y, "+")
    o2(c, 10.05, y)
    words(c, 11.1, y, "+")
    water(c, 12.2, y)
    for x, t in ((1.1, "CO₂"), (3.95, "2 H₂O"), (8.0, "CH₂O"), (10.05, "O₂"), (12.2, "H₂O, new")):
        words(c, x, 0.85, t)
    words(c, 6.7, 0.3, "ring: this atom was in the water", "mutedtext")

"""T4, Chapter 7: the count for one molecule of chlorine."""

from _t4_07 import arrow, cell, CHLORINE_INK, electron, ENERGY, HYDROGEN_INK, ion, page, SALT_INK, says, SODA_INK, two, words

from chb.figlib import FULL, figure

H = 2.9


@figure("t4-07-three-from-one-cell", size=(FULL, H), aspect="auto", kind="particles",
        alt="A cell in two halves. On the left two chloride ions give two electrons to the wire and become one molecule of chlorine. Two sodium ions cross the wall. On the right two electrons arrive, one molecule of hydrogen forms and two hydroxide ions stand beside the two sodium ions.")
def f(c):
    page(c, FULL, H)
    m = cell(c, 2.6, 0.9, 10.8, 5.2, wires=1.1)
    c.path([(2.95, 6.3), (2.95, 6.6), (10.45, 6.6), (10.45, 6.3)], color="ink", width=1.4)
    for x in (6.2, 7.2):
        electron(c, x, 6.6)
    words(c, 4.6, 6.95, "two electrons in the wire", colour=ENERGY)
    arrow(c, [(7.7, 6.95), (9.0, 6.95)], colour=ENERGY)
    ion(c, 4.1, 4.2, "Cl", ghost=True)
    ion(c, 4.1, 3.4, "Cl", ghost=True)
    arrow(c, [(3.75, 3.8), (3.2, 3.8)], colour=CHLORINE_INK)
    two(c, 1.35, 3.8, "Cl2", 0.26)
    arrow(c, [(2.45, 3.8), (1.95, 3.8)], colour=CHLORINE_INK)
    words(c, 1.35, 3.1, ["one molecule", "of chlorine"], colour=CHLORINE_INK)
    for y in (2.5, 1.6):
        ion(c, 5.6, y, "Na", ghost=True)
        arrow(c, [(5.95, y), (7.6, y)], colour=SALT_INK)
        ion(c, 7.95, y, "Na")
        ion(c, 8.6, y, "OH")
    words(c, 8.6, 4.3, ["two water take", "two electrons"], colour=SODA_INK)
    two(c, 12.1, 3.8, "H2", 0.26)
    arrow(c, [(10.95, 3.8), (11.55, 3.8)], colour=HYDROGEN_INK)
    words(c, 12.1, 3.1, ["one molecule", "of hydrogen"], colour=HYDROGEN_INK)
    words(c, 12.15, 1.9, ["two pairs of", "caustic soda"], colour=SODA_INK)
    words(c, 4.0, 0.5, "side of the chlorine", colour=CHLORINE_INK)
    words(c, 9.4, 0.5, "side of the soda", colour=SODA_INK)
    says(c, 13.3, 0.5, "drawn")

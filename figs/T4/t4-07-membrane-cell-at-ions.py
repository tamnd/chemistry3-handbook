"""T4, Chapter 7: inside a cell with a membrane."""

from _t4_07 import arrow, cell, CHLORINE_INK, HYDROGEN_INK, ion, MASS, page, ROUND, SALT_INK, says, SODA_INK, two, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-07-membrane-cell-at-ions", size=(FULL, H), aspect="auto", kind="particles",
        alt="A cell in two halves with a wall between. Sodium ions cross the wall from left to right. Chloride ions stay on the left, hydroxide ions stay on the right. Strong salt water enters on the left and spent salt water leaves; water enters on the right and caustic soda leaves. Chlorine rises on the left, hydrogen on the right.")
def f(c):
    page(c, FULL, H)
    m = cell(c, 3.6, 1.0, 9.8, 6.0, wires=0.3)
    for x, y in ((4.8, 4.6), (5.5, 3.8), (4.8, 2.2), (5.3, 1.45)):
        ion(c, x, y, "Cl")
    for x, y in ((8.6, 4.8), (8.0, 3.9), (8.7, 2.3), (7.9, 1.5), (8.7, 3.4)):
        ion(c, x, y, "OH")
    for y in (4.7, 3.2, 2.0):
        ion(c, 6.05, y, "Na")
        arrow(c, [(6.35, y), (7.25, y)], colour=SALT_INK)
    ion(c, 7.7, 2.9, "Na")
    for x, name, ink, text in ((4.45, "Cl2", CHLORINE_INK, "chlorine"), (8.95, "H2", HYDROGEN_INK, "hydrogen")):
        two(c, x, 5.35, name, 0.17)
        arrow(c, [(x, 5.6), (x, 6.75)], colour=ink)
        words(c, x + (0.35 if x < 7 else -0.35), 6.95, text, colour=ink, pos="center")
    for y, text in ((5.0, ["strong", "salt water"]), (1.8, ["spent", "salt water"])):
        words(c, 1.3, y, text, colour=MASS)
    arrow(c, [(2.4, 5.0), (3.5, 5.0)])
    arrow(c, [(3.5, 1.8), (2.4, 1.8)])
    arrow(c, [(0.9, 2.4), (0.9, 4.4)], colour=MASS)
    words(c, 1.95, 3.4, ["made strong", "again"], colour=MASS)
    words(c, 12.1, 1.8, "water", colour=MASS)
    arrow(c, [(11.2, 1.8), (9.9, 1.8)])
    arrow(c, [(9.9, 5.0), (11.0, 5.0)], colour=SODA_INK)
    words(c, 12.1, 5.0, ["caustic", "soda"], colour=SODA_INK)
    words(c, m, 0.5, "the membrane", colour=ROUND)
    says(c, 13.3, 0.4, "drawn, not to scale")

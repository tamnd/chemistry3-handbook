"""T4, Chapter 7: the cell after three pairs of electrons, the still picture of count-the-pairs."""

from _t4_07 import cell, CHLORINE_INK, electron, ENERGY, GREY, HYDROGEN_INK, ion, page, panel, SODA_INK, two, words

from chb.figlib import FULL, figure

H = 2.9


@figure("t4-07-count-by-steps", size=(FULL, H), aspect="auto", kind="particles",
        alt="A cell after three steps. On the left three molecules of chlorine have formed, on the right three molecules of hydrogen and six pairs of sodium and hydroxide ions. A counter below: 6 electrons, 3 chlorine, 3 hydrogen, 6 caustic soda.")
def f(c):
    page(c, FULL, H)
    n = 3
    cell(c, 2.6, 1.6, 10.8, 5.6, wires=0.7)
    c.path([(2.95, 6.3), (2.95, 6.7), (10.45, 6.7), (10.45, 6.3)], color="ink", width=1.4)
    for k in range(2 * n):
        electron(c, 5.4 + 0.52 * k, 6.7)
    for k in range(4 - n):
        for i in range(2):
            ion(c, 4.2 + 0.7 * i, 2.2 + 0.8 * k, "Cl")
            ion(c, 5.6, 2.2 + 0.8 * k, "Na") if i == 0 else ion(c, 6.25, 2.2 + 0.8 * k, "Na")
    for k in range(n):
        two(c, 1.4, 4.9 - 0.75 * k, "Cl2", 0.22)
        two(c, 12.0, 4.9 - 0.75 * k, "H2", 0.22)
        for i in range(2):
            ion(c, 7.35 + 1.45 * i, 4.6 - 1.0 * k, "Na", 0.25)
            ion(c, 7.9 + 1.45 * i, 4.6 - 1.0 * k, "OH", 0.25)
    words(c, 1.4, 5.5, "chlorine", colour=CHLORINE_INK)
    words(c, 12.0, 5.5, "hydrogen", colour=HYDROGEN_INK)
    panel(c, 1.2, 0.2, 12.26, 1.2)
    for x, t, ink in ((2.6, "electrons: 6", ENERGY), (5.2, "chlorine: 3", CHLORINE_INK), (7.8, "hydrogen: 3", HYDROGEN_INK), (10.6, "caustic soda: 6", SODA_INK)):
        words(c, x, 0.7, t, colour=ink)

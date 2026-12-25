"""M1, Chapter 12, fig:rop-check-which-opens. Four rings with their strain or their heat."""

from _m1_12 import FULL, GREY, STRAIN, W, data, figure, page, panel, shape, words

FOUR = (("A", "delta-valerolactone", "heat", data()["delta-valerolactone"][0]), ("B", "cyclohexene", "strain", STRAIN[6]),
        ("C", "gamma-butyrolactone", "heat", data()["gamma-butyrolactone"][0]), ("D", "cyclopentene", "strain", STRAIN[5]))


@figure("m1-12-check-which-opens", size=(FULL, 1.6), kind="graph",
        alt="Four rings. A: a ring of six with an ester group, heat 12.2 kilojoules for each mole. B: a ring of six carbon atoms with a double bond, strain 10.5. C: a ring of five with an ester group, heat 5.4. D: a ring of five carbon atoms with a double bond, strain 28.5.")
def f(c):
    page(c, FULL, 1.6)
    wide = W / 4
    for k, (letter, name, what, e) in enumerate(FOUR):
        x = (k + 0.5) * wide
        panel(c, x - wide / 2 + 0.06, 0.05, x + wide / 2 - 0.06, 4.0, k=0.95)
        words(c, x - wide / 2 + 0.4, 3.6, r"\textbf{" + letter + "}")
        shape(c, name, x, 2.4, bond=0.62)
        words(c, x, 0.95, f"{e:.1f} kJ/mol")
        words(c, x, 0.45, what, GREY)

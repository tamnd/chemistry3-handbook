"""M1, Chapter 12, fig:rop-strain-is-not-all. Six rings, their atoms, their fuel and what they do."""

from _m1_12 import FULL, GREY, RIGHT, STRAIN, W, WRONG, cross, data, figure, hook, page, shape, words

ROWS = (("cyclopentene", "cyclopentene", 5, f"{STRAIN[5]:.1f}", "strain", "yes, when it is cold", 1),
        ("cyclohexene", "cyclohexene", 6, f"{STRAIN[6]:.1f}", "strain", "no", 0),
        ("cyclooctene-cis", "cyclooctene", 8, f"{STRAIN[8]:.1f}", "strain", "yes", 1),
        ("gamma-butyrolactone", "γ-butyrolactone", 5, f"{data()['gamma-butyrolactone'][0]}", "heat", "only cold and concentrated", 0),
        ("delta-valerolactone", "δ-valerolactone", 6, f"{data()['delta-valerolactone'][0]}", "heat", "yes, up to 155 °C", 1),
        ("l-lactide", "L-lactide", 6, "17 to 21", "heat", "yes", 1))


@figure("m1-12-strain-is-not-all", size=(FULL, 3.58), kind="graph",
        alt="A table of six rings. Cyclopentene, five atoms, strain 28.5, opens when it is cold. Cyclohexene, six atoms, strain 10.5, does not. Cyclooctene, eight atoms, strain 31.0, opens. Gamma-butyrolactone, five atoms, heat 5.4, opens only cold and concentrated. Delta-valerolactone, six atoms, heat 12.2, opens up to 155 degrees. L-Lactide, six atoms, heat 17 to 21, opens.")
def f(c):
    page(c, FULL, 3.58)
    top, step = 8.2, 1.34
    for x, t in ((0.2, "ring"), (4.35, "atoms"), (5.9, "kJ/mol"), (8.5, "long chains at 1 mol/L?")):
        words(c, x, top + 0.6, r"\textbf{" + t + "}", pos="right")
    for k, (record, name, n, e, what, does, ok) in enumerate(ROWS):
        y = top - step * (k + 0.5) + 0.2
        c.segment((0.1, y + step / 2), (W - 0.1, y + step / 2), color="#D4D4D8", width=0.8)
        shape(c, record, 1.0, y, bond=0.42)
        words(c, 2.05, y, name, pos="right")
        words(c, 4.85, y, str(n))
        words(c, 6.5, y, e)
        words(c, 7.35, y, what, GREY, "right")
        (hook if ok else cross)(c, 8.75, y, colour=RIGHT if ok else WRONG)
        words(c, 9.05, y, does, pos="right")

"""Q1, Chapter 14, fig:mis-rest-does-not-cancel. Two nitrogen atoms and the molecule, by one determinant and in truth."""

from _q1_14 import BETTER, FULL, INK, KINETIC, ONE, TRUE, WALL, page, spin, text

from chb.figlib import figure

H = 3.55
ONE_BOND, ATOMS, BOND = 5.2, 10.2, 9.9                            # eV: the bond by one determinant, the rest of two atoms, the measured bond
MOLECULE = ATOMS + BOND - ONE_BOND
assert abs(MOLECULE - 14.9) < 0.01


@figure("q1-14-rest-does-not-cancel", size=(FULL, H), kind="graph",
        alt="An energy scale with two columns. Left the atoms: from the level of one determinant the true level is 10.2 electronvolts lower. Right the molecule: its level by one determinant lies 5.2 below the atoms, and the true one 14.9 lower still. So the true bond is 9.9.")
def levels(c):
    page(c, FULL, H)
    top, k = 7.45, 0.32
    y = {"a1": 0, "m1": -ONE_BOND, "a2": -ATOMS, "m2": -ATOMS - BOND}
    y = {q: top + k * v for q, v in y.items()}
    a, m = 3.0, 8.6
    for x, one, two, words, value in ((a, y["a1"], y["a2"], "four pairs", "10.2 eV"), (m, y["m1"], y["m2"], "seven pairs", "14.9 eV")):
        c.segment((x - 1.2, one), (x + 1.2, one), color=ONE, width=2.0, dash="dashed")
        c.segment((x - 1.2, two), (x + 1.2, two), color=TRUE, width=2.2)
        c.arrow((x, one - 0.06), (x, two + 0.06), color=KINETIC, width=1.4)
        text(c, x - 0.08, (one + two) / 2 + 0.22, "the rest", KINETIC, "left", gap=3)
        text(c, x - 0.08, (one + two) / 2 - 0.22, value, KINETIC, "left", gap=3)
        text(c, x, 0.35, words, INK)
    text(c, a, y["a1"], "two N", INK, "above", gap=5, size="small")
    text(c, m, y["m1"], r"$\mathrm{N_2}$", INK, "above", gap=5, size="small")
    for u, v, x, words, col, dash in ((y["a1"], y["m1"], 5.6, "5.2 eV", ONE, "dashed"), (y["a2"], y["m2"], 5.6, "9.9 eV", TRUE, "solid")):
        c.segment((a + 1.2, u), (x + 0.3, u), color=WALL, width=0.7, dash="dotted")
        c.segment((x - 0.3, v), (m - 1.2, v), color=WALL, width=0.7, dash="dotted")
        c.arrow((x, u), (x, v), color=col, width=1.4)
        text(c, x, (u + v) / 2, words, INK, "right", gap=4)
    text(c, m + 1.25, y["m1"], "one determinant", ONE, "right", gap=4)
    text(c, m + 1.25, y["m2"], "in truth", TRUE, "right", gap=4)

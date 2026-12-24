"""Q1, Chapter 14, fig:mis-two-by-two-for-h2. The table of the two configurations of H2 in the smallest set, the two levels, and the mixture."""

from _q1_14 import BETTER, FULL, INK, KINETIC, ONE, WALL, level, math, page, text, two_by_two

from chb.figlib import figure

H = 2.75
E1, E2, K = -1.1167, 0.4606, 0.1813                               # as the example prints them, from the card
LOW, SHARE = two_by_two(-1.11671, 0.46058, 0.18126)              # the same with all digits
HIGH = E1 + E2 - LOW
assert round(LOW, 4) == -1.1373 and round(E1 - LOW, 4) == 0.0206 and round(SHARE, 3) == 0.013


@figure("q1-14-two-by-two-for-h2", size=(FULL, H), kind="drawing",
        alt="Left a table of two by two with minus 1.1167 and plus 0.4606 on the diagonal and 0.1813 in the two other places. Right two levels, the pair in psi 1 and the pair in psi 2, joined by a tie, and beside them the two levels of the mixture, the lower one 0.0206 hartree deeper.")
def table(c):
    page(c, FULL, H)
    # the table
    x, y, s = 1.75, 3.0, 1.45
    for i, row in enumerate(((E1, K), (K, E2))):
        for j, v in enumerate(row):
            text(c, x + s * j, y + 0.45 - 0.9 * i, f"${v:.4f}$", INK if i == j else KINETIC)
    for side in (-1, 1):
        a = x + 0.5 * s + side * 1.6
        c.path([(a - 0.15 * side, y + 0.95), (a, y + 0.95), (a, y - 0.95), (a - 0.15 * side, y - 0.95)], color=INK, width=1.0)
    for j in (0, 1):
        text(c, x + s * j, y + 1.35, rf"$\psi_{j + 1}^2$", INK)
        text(c, 0.62, y + 0.45 - 0.9 * j, "", INK)
    text(c, x + 0.5 * s, y - 1.4, r"in $E_\mathrm{h}$", INK)
    # the levels, not to scale
    f = lambda e: 1.75 + 2.7 * (e - E1) / (E2 - E1)
    a, b, w = 6.7, 10.5, 1.5
    level(c, a, f(E1), w, "", ONE, n=0)
    level(c, a, f(E2), w, "", ONE, n=0)
    text(c, a, f(E1) + 0.02, r"pair in $\psi_1$", INK, "below", gap=5)
    text(c, a, f(E2), r"pair in $\psi_2$", INK, "above", gap=5)
    c.arrow((a, 0.5 * (f(E1) + f(E2)) - 0.05), (a, f(E1) + 0.12), color=KINETIC, width=1.3)
    c.arrow((a, 0.5 * (f(E1) + f(E2)) + 0.05), (a, f(E2) - 0.12), color=KINETIC, width=1.3)
    text(c, a, 0.5 * (f(E1) + f(E2)), r"tie $K_{12}$", KINETIC, "left", gap=6)
    drop = 0.55
    for e, g, words in ((E1, f(E1) - drop, "$-1.1373$"), (E2, f(E2) + drop, f"${HIGH:+.4f}$")):
        level(c, b, g, w, words, BETTER)
        c.segment((a + w / 2, f(e)), (b - w / 2, g), color=WALL, width=0.7, dash="dashed")
    c.segment((a + w / 2 + 0.05, f(E1)), (b + w / 2 + 0.2, f(E1)), color=WALL, width=0.5, dash="dotted")
    c.arrow((b + 0.3, f(E1)), (b + 0.3, f(E1) - drop + 0.04), color=BETTER, width=1.2)
    text(c, b + 0.3, f(E1), "0.0206 lower", BETTER, "above", gap=3)
    text(c, a, 0.4, "without a tie", INK, size="small")
    text(c, b, 0.4, "mixed", INK, size="small")
    text(c, x + 0.5 * s, 0.4, "the table", INK, size="small")
    assert math.isclose(LOW + HIGH, E1 + E2) and abs(two_by_two(E1, E2, K)[0] - LOW) < 1e-4

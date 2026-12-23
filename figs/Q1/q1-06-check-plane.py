"""Q1, Chapter 6, fig:spi-check-plane. For the check: four functions on the plane, 2 and 4 are of the minus kind."""

from _q1_06 import FULL, INK, np, page, pair, plane, text

from chb.figlib import figure

H = 1.95
F = [pair(0, 1, 1), pair(-1, 1, 3), pair(0, 2, 1), pair(-1, 2, 3)]
G = np.linspace(0, 1, 21)
X, Y = np.meshgrid(G, G, indexing="ij")
assert [bool(np.allclose(f(X, Y), -f(Y, X))) for f in F] == [False, True, False, True]
assert [bool(np.abs(f(G, G)).max() < 1e-9) for f in F] == [False, True, False, True]


@figure("q1-06-check-plane", size=(FULL, H), kind="graph",
        alt="Four squares. In the first a round blue hill lies in the middle. In the second the function is zero on the diagonal and has opposite signs on its two sides. In the third a blue hill lies left and an orange one right, "
            "both across the diagonal. In the fourth the function is again zero on the diagonal, with opposite signs on its two sides.")
def four(c):
    page(c, FULL, H)
    s = 2.7
    for i, f in enumerate(F):
        x = 0.7 + 3.25 * i
        plane(c, x, 0.75, s, f, words=i == 0)
        text(c, x + s / 2, 0.75 + s, str(i + 1), INK, "above", gap=4, size="normalsize")

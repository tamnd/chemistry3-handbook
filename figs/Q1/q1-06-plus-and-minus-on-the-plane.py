"""Q1, Chapter 6, fig:spi-plus-and-minus-on-the-plane. The product with names, the plus kind and the minus kind for the states 1 and 2 of a flat box."""

from _q1_06 import FULL, INK, np, page, pair, plane, text

from chb.figlib import figure

H = 2.25
G = np.linspace(0, 1, 21)
X, Y = np.meshgrid(G, G, indexing="ij")
assert np.allclose(pair(1, 1, 2)(X, Y), pair(1, 1, 2)(Y, X)) and np.allclose(pair(-1, 1, 2)(X, Y), -pair(-1, 1, 2)(Y, X))


@figure("q1-06-plus-and-minus-on-the-plane", size=(FULL, H), kind="graph",
        alt="Three squares. The product has a blue hill in the lower half and an orange one in the upper half, and it does not care about the diagonal. The plus kind has a blue hill on the diagonal near the lower corner and an orange "
            "one near the upper corner. The minus kind has an orange hill above the diagonal and a blue one below it, and it is zero on the whole diagonal.")
def kinds(c):
    page(c, FULL, H)
    s = 3.6
    for x, kind, title in ((0.75, 0, "product with names"), (5.2, 1, "plus kind"), (9.65, -1, "minus kind")):
        plane(c, x, 0.75, s, pair(kind, 1, 2), top=2.65)
        text(c, x + s / 2, 0.75 + s, title, INK, "above", gap=4, size="small")

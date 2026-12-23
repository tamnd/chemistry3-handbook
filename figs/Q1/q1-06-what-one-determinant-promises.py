"""Q1, Chapter 6, fig:spi-what-one-determinant-promises. One determinant: a hole for equal spins, none for opposite spins. The curves are those of a flat box."""

from _q1_06 import FULL, INK, KINETIC, SQUARE, base, density, electron, frame, held, page, psi, second, spin, text

from chb.figlib import figure

H, FIRST = 2.6, 0.3


@figure("q1-06-what-one-determinant-promises", size=(FULL, H), kind="graph",
        alt="Two boxes with a first electron at 0.3 of the length. Left, equal spins: the curve of the second electron is zero at the first one. Right, opposite spins in the lowest state: the curve is one hill in the middle, wherever the first electron is.")
def promises(c):
    page(c, FULL, H)
    for i, (title, up, g, words) in enumerate((("equal spins", True, second(-1, FIRST), "in the determinant: the hole"),
                                               ("opposite spins", False, lambda y: float(psi(1, y)) ** 2, "not in it: how they avoid each other"))):
        x = 0.7 + 6.8 * i
        f = frame(c, (0, 1), (0, 3.4), (x, 1.45, x + 5.4, 5.1))
        base(c, f, (0, FIRST, 1), words="")
        density(c, f, g, SQUARE, width=2.2, fill=True)
        held(c, f, FIRST, 3.1)
        text(c, *f(0.5, 3.4), title, INK, "above", gap=8, size="small")
        spin(c, f(0.5, 0)[0] + 1.65, 5.62, True, 0.2, 1.3, KINETIC)
        spin(c, f(0.5, 0)[0] + 1.95, 5.62, up, 0.2, 1.3, SQUARE)
        text(c, x + 2.7, 0.55, words, INK)

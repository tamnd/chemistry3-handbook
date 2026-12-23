"""Q1, Chapter 6, fig:spi-equal-states-give-zero. Both electrons in the state 1 of the box: the product minus its mirror image is zero everywhere."""

from _q1_06 import FULL, INK, np, page, pair, plane, text

from chb.figlib import figure

H = 2.25
G = np.linspace(0, 1, 21)
X, Y = np.meshgrid(G, G, indexing="ij")
assert np.abs(pair(-1, 1, 1)(X, Y)).max() < 1e-12


@figure("q1-06-equal-states-give-zero", size=(FULL, H), kind="graph",
        alt="Three squares with a minus sign and an equals sign between them. The first two show the same round blue hill in the middle. The third is empty, and it says zero everywhere.")
def zero(c):
    page(c, FULL, H)
    s, f = 3.4, pair(0, 1, 1)
    for x, fn, title in ((0.75, f, "the product"), (5.25, f, "its mirror image"), (9.75, None, "the difference")):
        plane(c, x, 0.8, s, fn, words=x < 1, diagonal=fn is not None)
        text(c, x + s / 2, 0.8 + s, title, INK, "above", gap=4, size="small")
    for x, w in ((4.7, "$-$"), (9.2, "$=$")):
        c.text((x, 0.8 + s / 2), w, pos="center", size="Large", gap=0)
    c.text((9.75 + s / 2, 0.8 + s * 0.5), "zero everywhere", pos="center", size="footnotesize", gap=1)

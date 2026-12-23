"""Q1, Chapter 5, fig:hat-five-d-functions. Three clover leaves on the axes add up to zero, and the difference of two of them is the odd one."""

from _q1_05 import FORM, FULL, INK, axes3, np, page, shape, text

from chb.figlib import figure

H = 3.6
NAMES = {"dx2y2": r"$x^2 - y^2$", "dy2z2": r"$y^2 - z^2$", "dz2x2": r"$z^2 - x^2$"}
_v = np.random.default_rng(5).normal(size=(3, 500))
_v /= np.linalg.norm(_v, axis=0)
assert np.allclose(sum(FORM[k](*_v) for k in NAMES), 0) and np.allclose(FORM["dz2x2"](*_v) - FORM["dy2z2"](*_v), FORM["dz2"](*_v))


@figure("q1-05-five-d-functions", size=(FULL, H), kind="orbital",
        alt="Above, three clover leaves with their leaves on the axes, x and y, y and z, and z and x, with plus signs between them and equals zero at the end. Below, the third one minus the second one gives the shape of d with z "
            "squared: two long leaves along z and a ring.")
def leaves(c):
    page(c, FULL, H)
    k = 1.3
    for x, form in zip((1.8, 5.6, 9.4), NAMES):
        axes3(c, (x, 7.1), k, 1.1, hidden=shape(c, (x, 7.1), k, form), longer=1.7)
        text(c, x, 5.2, NAMES[form], INK, size="small")
    for x, t in ((3.8, "+"), (7.6, "+")):
        text(c, x, 7.1, t, INK, size="large")
    text(c, 12.1, 7.1, "= 0", INK, size="large")
    for x, form in ((1.8, "dz2x2"), (5.6, "dy2z2")):
        axes3(c, (x, 2.5), k, 1.1, hidden=shape(c, (x, 2.5), k, form), longer=1.7)
        text(c, x, 0.45, NAMES[form], INK, size="small")
    axes3(c, (9.9, 2.5), 0.85, 2.2, hidden=shape(c, (9.9, 2.5), 0.85, "dz2"), longer=1.2)
    text(c, 9.9, 0.45, r"$3z^2 - r^2$", INK, size="small")
    text(c, 3.8, 2.5, r"$-$", INK, size="large")
    text(c, 7.6, 2.5, "=", INK, size="large")

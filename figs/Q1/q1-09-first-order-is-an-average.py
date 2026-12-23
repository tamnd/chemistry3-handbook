"""Q1, Chapter 9, fig:nud-average. The first order of the tilt: cloud times floor, and the area under the product."""

from _q1_09 import FULL, INK, KINETIC, SQUARE, TILT, TOTAL, W, area, frame, line, np, page, psi, text, under

from chb.figlib import figure

H = 2.2
xs = np.linspace(0, 1, 4001)
AREA = float(np.trapezoid([TILT * x * psi(1, x) ** 2 for x in xs], xs))
assert abs(AREA - 0.1) < 1e-6


@figure("q1-09-first-order-is-an-average", size=(FULL, H), kind="graph",
        alt="Three graphs over the box in a row with a times sign and an equals sign. The cloud, one round hill. The floor, a straight line from 0 to 0.2 eV. Their product, a hill that leans to the right, with an area of 0.100 eV under it.")
def average(c):
    page(c, FULL, H)
    w = 3.3
    x = (0.75, 5.3, W - w - 0.35)
    f = [frame(c, (0, 1), (0, top), (a, 1.05, a + w, 4.6)) for a, top in zip(x, (2.2, 0.32, 0.32))]
    under(c, f[0], lambda u: psi(1, u) ** 2, 0, 1)
    line(c, f[0], lambda u: psi(1, u) ** 2, 0, 1, SQUARE)
    area(c, f[1], [(0, 0), (1, 0), (1, TILT)], KINETIC, 0.8)
    c.segment(f[1](0, 0), f[1](1, TILT), color=KINETIC, width=1.8)
    text(c, *f[1](1, TILT), "0.2 eV", KINETIC, "above left", gap=3)
    g = lambda u: TILT * u * psi(1, u) ** 2
    under(c, f[2], g, 0, 1, TOTAL, 0.78)
    line(c, f[2], g, 0, 1, TOTAL)
    text(c, *f[2](0.58, 0.09), "0.100 eV", INK)
    for q, words in zip(f, (r"$\psi_1^2$", r"$\hat H'$", r"$\psi_1\hat H'\psi_1$")):
        q.axes("", "", xticks=[0, 1], yticks=[], over=(0.2, 0.2))
        text(c, *q(0, q.yr[1]), words, INK, "right", gap=6)
        text(c, *q(0.5, 0), "$x/L$", INK, "below", gap=6)
    text(c, (x[0] + w + x[1]) / 2, 2.6, r"$\times$", INK, size="large")
    text(c, (x[1] + w + x[2]) / 2 + 0.05, 2.6, "$=$", INK, size="large")

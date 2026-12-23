"""P3, Chapter 8, fig:fug-check-phi. The function under the integral for three gases, without numbers."""

from _p3_08 import HEAT, MATTER, WORK, line, page, physics, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
P = 0.8
GASES = {"A": (lambda p: -0.62 - 0.12 * p, WORK), "B": (lambda p: 0.42 + 0.1 * p, HEAT), "C": (lambda p: -0.42 + 0.68 * p, MATTER)}


@figure("p3-08-check-phi", size=(W, 2.6), aspect="auto", kind="graph",
        alt="Three lines of (pV/(RT) - 1)/p against pressure, with a dashed line at one pressure. Line A lies below zero all the way. Line B lies above zero all the way. Line C starts below "
            "zero and crosses it at about three quarters of the way to the dashed line.")
def check(c):
    page(c, W, 2.6)
    f = physics.Frame(c, (0, 1), (-0.9, 0.7), box=(1.0, 0.9, 10.6, 5.7))
    f.axes("", "", "", "", xticks=(), yticks=(0,))
    c.segment(tuple(f(0, 0)), tuple(f(1, 0)), color="ink", width=1.0)
    c.segment(tuple(f(P, -0.9)), tuple(f(P, 0.7)), color="ink", width=1.0, dash="dashed")
    n = 400
    areas = {}
    for g, (h, col) in GASES.items():
        line(c, f, [(k / 50, h(k / 50)) for k in range(51)], col, 2.0)
        words(c, 10.75, f(0, h(1))[1], g, col, pos="right")
        areas[g] = sum(h((k + 0.5) * P / n) for k in range(n)) * P / n
    assert areas["A"] < 0 < areas["B"] and areas["C"] < -0.05 and GASES["C"][0](P) > 0 and 0.74 < 0.42 / 0.68 / P < 0.8, areas
    words(c, 0.1, 6.2, r"$(pV_\mathrm{m}/(RT) - 1)/p$", "mutedtext", pos="right")
    words(c, 5.8, 0.35, "pressure")

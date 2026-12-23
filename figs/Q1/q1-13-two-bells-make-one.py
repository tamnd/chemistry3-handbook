"""Q1, Chapter 13, fig:scf-two-bells-make-one. A narrow bell times a wide one is a bell between them."""
from _q1_13 import BOTH, FILL, FULL, ONE, TWO, frame, math, page, tint

from chb.figlib import figure

G1, G2, A, B = 1.2, 0.4, 0.0, 1.6


@figure("q1-13-two-bells-make-one", size=(FULL, 2.7), kind="graph",
        alt="Three bell curves on one line. A narrow blue bell with the exponent 1.2 stands at 0 and a wide orange one with 0.4 at 1.6 bohr, both of height 1. "
            "Their violet product stands at 0.4 bohr, nearer to the narrow bell. It has the exponent 1.6 and the height 0.46.")
def product(c):
    page(c, FULL, 2.7)
    p, mu = G1 + G2, G1 * G2 / (G1 + G2)
    at, high = (G1 * A + G2 * B) / p, math.exp(-mu * (A - B) ** 2)
    assert abs(p - 1.6) < 1e-9 and abs(at - 0.4) < 1e-9 and round(high, 2) == 0.46
    one, two = (lambda x: math.exp(-G1 * (x - A) ** 2)), (lambda x: math.exp(-G2 * (x - B) ** 2))
    both = lambda x: one(x) * two(x)  # noqa: E731
    assert all(abs(both(x) - high * math.exp(-p * (x - at) ** 2)) < 1e-12 for x in (-1, 0.2, 2))
    f = frame(c, (-3, 6), (0, 1), (0.5, 1.05, 11.7, 5.6))
    f.axes("x", "", "a_0", xticks=range(-3, 7), yticks=(), grid=False, over=0.25)
    pts = f.fn(both, -2.2, 3)
    c.path([f(-2.2, 0), *pts, f(3, 0)], closed=True, color=None, fill=tint(BOTH, 0.65), layer=FILL)
    f.curve(one, -3, 6, color=ONE, width=1.6)
    f.curve(two, -3, 6, color=TWO, width=1.6)
    c.path(pts, color=BOTH, width=1.6)
    for x, y, colour in ((A, 1, ONE), (B, 1, TWO), (at, high, BOTH)):
        c.segment(f(x, 0), f(x, y), color=colour, width=0.8, dash="dashed")
    c.text(f(-0.75, 0.86), "narrow bell", pos="left", color=ONE)
    c.label(f(-0.75, 0.86) - (0, 0.45), "g = 1.2", pos="left", color=ONE)
    c.text(f(2.65, 0.86), "wide bell", pos="right", color=TWO)
    c.label(f(2.65, 0.86) - (0, 0.45), "g' = 0.4", pos="right", color=TWO)
    c.text((1.0, 2.95), "product", pos="right", gap=0, color=BOTH)
    c.label((1.0, 2.5), "p = 1.6", pos="right", gap=0, color=BOTH)
    c.path([(2.5, 2.75), f(0.0, both(0.0)) - (0.12, 0.05)], color=BOTH, width=0.7)
    c.label(f(A, 1), "A", pos="above", color=ONE)
    c.label(f(B, 1), "B", pos="above", color=TWO)
    c.label(f(at, high), "P", pos="above right", color=BOTH)

"""Q1, Chapter 13, fig:scf-move-the-bells. Two equal bells at three distances and their product."""
from _q1_13 import BOTH, FILL, FULL, ONE, TWO, frame, math, page, tint

from chb.figlib import figure

G = 0.5


@figure("q1-13-move-the-bells", size=(FULL, 2.2), kind="graph",
        alt="Three small graphs with two equal bells of exponent 0.5 and their product. At a distance of 1 bohr the product is high and the overlap 0.78. At 2 bohr the product is lower, 0.37. At 3 bohr it is nearly flat, 0.11. "
            "The product has the same width each time.")
def bells(c):
    page(c, FULL, 2.2)
    for i, (d, s) in enumerate(((1, 0.78), (2, 0.37), (3, 0.11))):
        x0 = 0.25 + 4.5 * i
        overlap = math.exp(-G / 2 * d * d)
        assert round(overlap, 2) == s
        one, two = (lambda x, d=d: math.exp(-G * (x + d / 2) ** 2)), (lambda x, d=d: math.exp(-G * (x - d / 2) ** 2))
        f = frame(c, (-4, 4), (0, 1), (x0, 1.55, x0 + 3.95, 4.3))
        pts = f.fn(lambda x, one=one, two=two: one(x) * two(x), -3, 3)
        c.path([f(-3, 0), *pts, f(3, 0)], closed=True, color=None, fill=tint(BOTH, 0.6), layer=FILL)
        f.curve(one, -4, 4, color=ONE, width=1.4)
        f.curve(two, -4, 4, color=TWO, width=1.4)
        c.path(pts, color=BOTH, width=1.4)
        c.segment(f(-4, 0), f(4, 0), width=0.8)
        for x in (-d / 2, d / 2):
            c.segment(f(x, 0) - (0, 0.1), f(x, 0) - (0, 0.4), color="muted", width=0.7)
        c.path([f(-d / 2, 0) - (0, 0.28), f(d / 2, 0) - (0, 0.28)], color="muted", width=0.7, arrow="<->" if d > 1 else "")
        c.label(f(0, 0) - (0, 0.75), rf"R = {d}\ a_0", pos="center")
        c.label((x0 + 1.97, 5.1), f"S = {s}", pos="center", color=BOTH)

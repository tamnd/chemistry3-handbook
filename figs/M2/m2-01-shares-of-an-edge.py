"""M2, Chapter 1, fig:cub-shares. Three walks from the corner of a cell to the place (1/2, 1/2, 0)."""

from _m2_01 import FULL, GREY, ONE, TWO, W, mark, page, panels, words
from chb.figlib import figure

WALKS = (((0, 0), (0.5, 0), (0.5, 0.5)), ((0, 0), (0, 0.5), (0.5, 0.5)), ((0, 0), (0.5, 0.5)))
assert all(w[-1] == (0.5, 0.5) for w in WALKS)


@figure("m2-01-shares-of-an-edge", size=(FULL, 2.05), kind="drawing",
        alt="The floor of a cell three times, as a square with the edges a and b. In the first picture arrows go half of a and then half of b, in the second one half of b and then half of a, in the third one straight along the diagonal. All end in the middle of the square.")
def f(c):
    page(c, FULL, 2.05)
    x = panels(c, (0.05, 4.5, 8.95, W - 0.05), 0.1, 4.6, (r"first $a$, then $b$", r"first $b$, then $a$", "straight"))
    k = 2.9
    for m, walk in zip(x, WALKS, strict=True):
        o = (m - k / 2 + 0.15, 1.05)
        c.polygon([(o[0] + k * a, o[1] + k * b) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))], fill="white", color="ink", width=1.0)
        for t, name in ((0, "0"), (0.5, r"$\tfrac12$"), (1, "1")):
            c.segment((o[0] + k * t, o[1] - 0.07), (o[0] + k * t, o[1] + 0.07), color="ink", width=0.8)
            c.segment((o[0] - 0.07, o[1] + k * t), (o[0] + 0.07, o[1] + k * t), color="ink", width=0.8)
            words(c, o[0] + k * t, o[1] - 0.32, name, GREY)
            if t:
                words(c, o[0] - 0.27, o[1] + k * t, name, GREY)
        words(c, o[0] + 0.75 * k, o[1] - 0.32, "$a$")
        words(c, o[0] - 0.27, o[1] + 0.75 * k, "$b$")
        for p, q in zip(walk, walk[1:], strict=False):
            q = tuple(a - 0.055 * (a > b) if q == (0.5, 0.5) else a for a, b in zip(q, p, strict=True))        # the head stops before the mark
            c.arrow((o[0] + k * p[0], o[1] + k * p[1]), (o[0] + k * q[0], o[1] + k * q[1]), color=ONE if p == (0, 0) else TWO, width=2.0)
        mark(c, (o[0] + k / 2, o[1] + k / 2), 0.09)
        c.text((o[0] + k / 2 + 0.2, o[1] + k / 2 + 0.42), r"$(\tfrac12, \tfrac12, 0)$", gap=0)

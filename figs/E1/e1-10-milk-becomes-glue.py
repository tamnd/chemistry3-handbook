"""E1, Chapter 10, fig:glu-milk-becomes-glue. The balls of casein in milk, after the acid and after the baking soda."""

from _e1_10 import CHAIN, WATER, box, coil, minus, page, polar, smooth, tangle, tint, words

from chb.figlib import FULL, figure

APART = ((0.75, 0.75), (2.1, 0.6), (3.4, 0.95), (1.2, 2.05), (2.65, 2.15), (0.65, 3.2), (2.0, 3.35), (3.45, 3.2))
CLUMP = ((1.25, 0.6), (2.05, 0.55), (2.85, 0.62), (1.62, 1.25), (2.45, 1.25), (0.85, 1.28), (3.25, 1.3), (2.05, 1.93))


@figure("e1-10-milk-becomes-glue", size=(FULL, 2.45), kind="particles",
        alt="Three blue frames. Left, milk: eight teal balls of wound chain lie far from each other, each with three minus signs. Middle, with acid: the eight balls have no sign and lie in one heap on "
            "the floor. Right, with baking soda: five long chains lie loose and cross each other, and nine minus signs sit on them.")
def milk(c):
    page(c, FULL, 2.45)
    y0, w, h = 1.45, 4.15, 3.95
    for k, (name, note) in enumerate((("milk", "they push each other away"), ("with acid", "no charge: they clump"), ("with baking soda", "the charge is back"))):
        x0 = 0.1 + 4.55 * k
        box(c, x0, y0, x0 + w, y0 + h, fill=tint(WATER, 0.82))
        words(c, x0 + w / 2, 5.75, name)
        words(c, x0 + w / 2, 0.85, note)
        if k < 2:
            for m, (a, b) in enumerate(APART if k == 0 else CLUMP):
                p = (x0 + a, y0 + b)
                c.circle(p, 0.38, color=CHAIN, width=1.0, fill=tint(CHAIN, 0.78))
                tangle(c, p, 0.36, seed=m + 3, steps=22)
                if k == 0:
                    for s in (90, 210, 330):
                        minus(c, polar(p, s + 20 * m, 0.42), 0.12)
        else:
            def ok(x, y, a=x0):
                return a + 0.2 < x < a + w - 0.2 and y0 + 0.2 < y < y0 + h - 0.2
            for m, q in enumerate(((0.5, 0.7), (3.5, 0.6), (0.6, 3.3), (3.4, 3.2), (2.0, 1.9))):
                pts = smooth(coil(ok, (x0 + q[0], y0 + q[1]), 17, 0.36, 40 + m, 55))
                c.path(pts, color=CHAIN, width=1.3)
                for i in ((20, 75) if m < 4 else (50,)):
                    minus(c, pts[i], 0.12)

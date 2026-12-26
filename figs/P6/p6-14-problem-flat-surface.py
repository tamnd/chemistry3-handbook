"""P6, Chapter 14, fig:top-flat-surface. An atom in a hollow, and one at the top that flies along the surface."""

from _p6_14 import ball, ENERGY, FULL, GREY, MANY, page, SMALL, sqrt, WAY, words

from chb.figlib import figure


@figure("p6-14-problem-flat-surface", size=(FULL, 2.8), kind="drawing",
        alt="A row of grey balls is the surface. Left a blue atom sits in a hollow, with short arrows in three directions. Right "
        "another one is higher, with long arrows along the surface, over a marked width of one hollow.")
def f(c):
    page(c, FULL, 2.8)
    for i in range(12):
        ball(c, 0.95 + 1.05 * i, 1.35, 0.52, color=GREY, k=0.6)
    ball(c, 3.57, 2.32, 0.42, color=WAY)
    for dx, dy in ((0.95, 0), (-0.95, 0), (0, 0.95), (0.62, 0.62), (-0.62, -0.62)):
        k = 0.52 / sqrt(dx * dx + dy * dy)
        if dy >= 0:
            c.arrow((3.57 + k * dx, 2.32 + k * dy), (3.57 + dx, 2.32 + dy), color=WAY, width=1.4)
    words(c, 3.57, 4.0, "in the hollow: it shakes")
    ball(c, 9.35, 4.3, 0.42, color=MANY)
    for s in (1, -1):
        c.arrow((9.35 + 0.55 * s, 4.3), (9.35 + 2.0 * s, 4.3), color=MANY, width=1.8)
    words(c, 9.35, 5.35, "at the top: it flies along the surface")
    c.segment((8.82, 3.0), (8.82, 3.7), color=MANY, width=0.8, dash="dashed")
    c.segment((9.88, 3.0), (9.88, 3.7), color=MANY, width=0.8, dash="dashed")
    c.arrow((8.85, 3.1), (9.85, 3.1), color=MANY, width=1.0)
    c.arrow((9.85, 3.1), (8.85, 3.1), color=MANY, width=1.0)
    words(c, 10.1, 3.1, "one hollow: 0.10 nm$^2$", pos="right", size=SMALL, color=MANY)
    c.arrow((6.4, 2.3), (6.4, 4.3), color=ENERGY, width=1.8)
    words(c, 6.25, 3.0, "price", pos="left", size=SMALL, color=ENERGY)
    words(c, 6.7, 0.4, "invented surface", size=SMALL, color=GREY)

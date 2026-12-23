"""Q1, Chapter 7, fig:gue-grid. The energy matrix of the box with a step as a table of areas, for four blocks."""

from _q1_07 import FULL, GREY, INK, MINUS, PLUS, STEP, WALL, BACK, frame, np, page, psi, signs, text, tint

from chb.figlib import figure

H = 3.55
SIDE = 1.62


@figure("q1-07-matrix-as-a-grid", size=(FULL, H), kind="graph",
        alt="A table with four rows and four columns. At the left of each row and over each column stands a state of the box. Each square holds the product of the two states, with the right half filled and shaded. The products "
            "are the same on both sides of the diagonal, and one such pair, row 3 and column 2 with row 2 and column 3, has a dark frame.")
def grid(c):
    page(c, FULL, H)
    x0, y0 = 2.0, 0.25
    for a in range(1, 5):
        row = y0 + (4 - a) * SIDE
        f = frame(c, (0, 1), (-1.6, 1.6), (0.35, row + 0.2, 1.75, row + SIDE - 0.2))
        c.segment(f(0, 0), f(1, 0), color=GREY, width=0.4)
        signs(c, f, lambda x, a=a: psi(a, x), 0, 1, fill=False, width=1.2)
        g = frame(c, (0, 1), (-1.6, 1.6), (x0 + (a - 1) * SIDE + 0.12, y0 + 4 * SIDE + 0.15, x0 + a * SIDE - 0.12, y0 + 4 * SIDE + 1.25))
        c.segment(g(0, 0), g(1, 0), color=GREY, width=0.4)
        signs(c, g, lambda x, a=a: psi(a, x), 0, 1, fill=False, width=1.2)
        text(c, x0 + (a - 0.5) * SIDE, y0 + 4 * SIDE + 1.62, f"$b = {a}$", INK)
        text(c, 0.35, row + SIDE - 0.1, f"$a = {a}$", INK, "right", gap=0)
        for b in range(1, 5):
            p, q = x0 + (b - 1) * SIDE, row
            c.path([(p, q), (p + SIDE, q), (p + SIDE, q + SIDE), (p, q + SIDE)], closed=True, color=GREY, width=0.5, fill="#F3F4F6" if a == b else "white", layer=BACK)
            c.path([(p + SIDE / 2, q), (p + SIDE, q), (p + SIDE, q + SIDE), (p + SIDE / 2, q + SIDE)], closed=True, color=None, fill=tint(WALL, 0.84), layer=BACK)
            h = frame(c, (0, 1), (-2.2, 2.2), (p + 0.08, q + 0.08, p + SIDE - 0.08, q + SIDE - 0.08))
            c.segment(h(0, 0), h(1, 0), color=GREY, width=0.4)
            signs(c, h, lambda x, a=a, b=b: psi(a, x) * psi(b, x), 0, 1, fill=False, width=0.8, n=161)
            signs(c, h, lambda x, a=a, b=b: psi(a, x) * psi(b, x), 0.5, 1, width=0.8, k=0.5, n=121)
    for a, b in ((3, 2), (2, 3)):
        p, q = x0 + (b - 1) * SIDE, y0 + (4 - a) * SIDE
        c.path([(p, q), (p + SIDE, q), (p + SIDE, q + SIDE), (p, q + SIDE)], closed=True, color=INK, width=2.0)
    assert abs(STEP[2, 1] - STEP[1, 2]) < 1e-12 and round(STEP[1, 2], 3) == -0.509
    t = x0 + 4 * SIDE + 0.35
    for y, words in ((6.0, "each square:"), (5.55, "one product,"), (5.1, "and its area over"), (4.65, "the raised half"), (3.4, "dark frames:"), (2.95, "row 3, column 2"), (2.5, "is row 2, column 3"),
                     (1.2, "on the diagonal"), (0.75, "each block"), (0.3, "by itself")):
        text(c, t, y, words, INK, "right", gap=0)

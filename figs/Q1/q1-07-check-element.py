"""Q1, Chapter 7, fig:gue-which-is-zero. For a check: three pairs of functions and a bump in the middle of the box."""

from _q1_07 import BACK, FULL, INK, MINUS, PLUS, WALL, frame, np, page, psi, step_matrix, text, tint, walls

from chb.figlib import figure

H = 2.3
BUMP = step_matrix(4, 5.0, 0.4, 0.6)
PAIRS = (("pair A", 1, 3), ("pair B", 1, 2), ("pair C", 2, 4))
assert abs(BUMP[0, 1]) < 1e-12 and abs(BUMP[0, 2]) > 0.5 and abs(BUMP[1, 3]) > 0.3


@figure("q1-07-check-element", size=(FULL, H), kind="graph",
        alt="Three boxes with a grey band in the middle. Pair A: a hill, and a function with a hill, a valley and a hill. Pair B: the hill, and a function that changes its sign once in the middle. Pair C: that one, and a "
            "function with four pieces of changing sign.")
def element(c):
    page(c, FULL, H)
    xs = np.linspace(0, 1, 201)
    for i, (name, a, b) in enumerate(PAIRS):
        x0 = 0.6 + i * 4.4
        f = frame(c, (0, 1), (-1.6, 1.6), (x0, 1.0, x0 + 3.6, 5.3))
        p, q = f(0.4, -1.6), f(0.6, 1.6)
        c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=None, fill=tint(WALL, 0.72), layer=BACK)
        c.segment(f(0, 0), f(1, 0), color=INK, width=0.5)
        c.path([f(x, psi(a, x)) for x in xs], color=PLUS, width=1.8)
        c.path([f(x, psi(b, x)) for x in xs], color=MINUS, width=1.6, dash="dashed")
        walls(c, x0, x0 + 3.6, 1.0, 5.4)
        text(c, x0 + 1.8, 0.5, name, INK)

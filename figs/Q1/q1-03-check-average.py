"""Q1, Chapter 3, fig:ope-check-average. A cloud with a long tail: A at the top, B at the average, C in the tail."""

from _q1_03 import INK, SQUARE, W75, frame, math, page, text, under

from chb.figlib import figure

H = 2.0
G = lambda r: 4 * r * r * math.exp(-2 * r)
MARKS = {"A": 1.0, "B": 1.5, "C": 2.66}


@figure("q1-03-check-average", size=(W75, H), kind="graph",
        alt="A cloud that begins at zero, rises to a top and falls slowly in a long tail to the right. Mark A stands at the top, mark B a little to the right of it, and mark C far out in the tail.")
def marks(c):
    page(c, W75, H)
    f = frame(c, (0, 4.6), (0, 0.62), (0.7, 1.0, 9.2, 4.5))
    f.axes("x", "", "", "", xticks=(), yticks=(), over=0.3)
    under(c, f, G, 0, 4.6, k=0.85)
    f.curve(G, 0, 4.6, color=SQUARE, width=1.8)
    for name, x in MARKS.items():
        c.segment(f(x, 0), f(x, G(x)), color=INK, width=1.2)
        text(c, *(f(x, 0) - (0, 0.4)), name, INK, size="normalsize")

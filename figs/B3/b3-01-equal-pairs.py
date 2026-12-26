"""B3, Chapter 1, fig:tfp-equal-pairs. The shares of the bases in the DNA of four living things. Data of 1952 from the table of the Wikipedia page on the rules of Chargaff."""

from _b3 import EDGE, GREY, page
from _b3_01 import plot, words
from _b3_strand import FILL
from chb.figlib import FULL, figure

DATA = (("human", 29.3, 30.0, 20.7, 20.0), ("maize", 26.8, 27.2, 22.8, 23.2), ("wheat", 27.3, 27.1, 22.7, 22.8), ("yeast", 31.3, 32.9, 18.7, 17.1))


@figure("b3-01-equal-pairs", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A square graph with the share of A or G on the lower side and that of T or C on the other side. Eight points lie close to the line of equal shares: G and C of yeast, human, wheat and maize below 25 percent, A and T of maize, wheat, human and yeast above it. A dashed cross marks 25 and 25.")
def equal_pairs(c):
    page(c, FULL, 3.2)
    at = plot(c, 1.3, 1.2, 6.3, 6.3, (15, 35), (15, 35), [15, 20, 25, 30, 35], [15, 20, 25, 30, 35], "percent of A, or of G", "percent of T, or of C")
    c.segment(at(15, 15), at(35, 35), color=EDGE, width=1.0)
    c.segment(at(25, 15), at(25, 35), color=GREY, width=1.0, dash="dashed")
    c.segment(at(15, 25), at(35, 25), color=GREY, width=1.0, dash="dashed")
    for name, a, t, g, k in DATA:
        for x, y, ink in ((a, t, FILL["A"]), (g, k, FILL["G"])):
            c.circle(at(x, y), 0.13, fill=ink, color=EDGE, width=0.8)
        near, far = {"human": ((0.2, -0.22, "right"),) * 2, "maize": ((-0.08, 0.36, "center"), (-0.2, 0.22, "left")), "wheat": ((0.22, -0.26, "right"),) * 2, "yeast": ((-0.22, 0.1, "left"), (0.22, -0.1, "right"))}[name]
        for x, y, (dx, dy, side) in ((a, t, near), (g, k, far)):
            p = at(x, y)
            words(c, p[0] + dx, p[1] + dy, name, side)
    for k, (ink, t) in enumerate(((FILL["A"], "A against T"), (FILL["G"], "G against C"))):
        c.circle((8.6, 6.9 - 0.55 * k), 0.13, fill=ink, color=EDGE, width=0.8)
        words(c, 8.9, 6.9 - 0.55 * k, t, "right")
    c.segment((8.35, 5.7), (8.75, 5.7), color=EDGE, width=1.0)
    words(c, 8.9, 5.7, "equal shares", "right")
    c.segment((8.35, 5.15), (8.75, 5.15), color=GREY, width=1.0, dash="dashed")
    words(c, 8.9, 5.15, "one quarter of each", "right")
    for j, row in enumerate((("percent", "A", "T", "G", "C"), *DATA)):
        y = 4.2 - 0.52 * j
        for i, w in enumerate(row):
            words(c, 8.3 if i == 0 else 9.4 + 0.92 * i, y, w if isinstance(w, str) else f"{w:.1f}", "right" if i == 0 else "center", "mutedtext" if j == 0 else "ink")
        if j == 0:
            c.segment((8.3, y - 0.26), (13.4, y - 0.26), width=0.9)

"""Q1, Chapter 7, fig:gue-lab-grid. The grid of the paper lab with a curve drawn by hand, read at eleven lines."""

from _q1_07 import BACK, FULL, INK, PLUS, TOTAL, frame, np, page, pieces, text

from chb.figlib import figure

H = 3.3
Y = (0, 1, 3, 5, 7, 8, 7, 6, 4, 2, 0)
assert round(pieces(Y), 3) == 1.142


def smooth(ys, n=20):
    """A soft curve through the points (Catmull and Rom)."""
    y = [2 * ys[0] - ys[1], *ys, 2 * ys[-1] - ys[-2]]
    out = []
    for i in range(1, len(y) - 2):
        p0, p1, p2, p3 = y[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append((i - 1 + t, 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)))
    return [*out, (len(ys) - 1.0, ys[-1])]


@figure("q1-07-lab-eleven-points", size=(FULL, H), kind="graph",
        alt="Squared paper, ten squares wide, with the lines 0 to 10. A soft curve rises from zero at line 0 to 8 at line 5 and falls to zero at line 10. Dots mark its heights at the lines: 0, 1, 3, 5, 7, 8, 7, 6, 4, 2, 0. "
            "Straight pieces join the dots.")
def grid(c):
    page(c, FULL, H)
    f = frame(c, (0, 10), (0, 9), (1.4, 1.35, 12.6, 7.7))
    for i in range(11):
        c.segment(f(i, 0), f(i, 9), color="light", width=0.5, layer=BACK)
        text(c, *f(i, 0), f"{i}", INK, "below", gap=4)
    for j in range(10):
        c.segment(f(0, j), f(10, j), color="light", width=0.5, layer=BACK)
        text(c, *f(0, j), f"{j}", INK, "left", gap=4)
    c.path([f(*p) for p in smooth(Y)], color=PLUS, width=2.0)
    c.path([f(i, y) for i, y in enumerate(Y)], color=TOTAL, width=0.9, dash="dashed")
    for i, y in enumerate(Y):
        c.point(f(i, y), color=TOTAL, r=2.4)
    c.segment(f(0, 0), f(0, 9), color=INK, width=1.4)
    c.segment(f(10, 0), f(10, 9), color=INK, width=1.4)
    c.segment(f(0, 0), f(10, 0), color=INK, width=0.8)
    text(c, 7.0, 0.35, "line", INK)
    text(c, 0.35, 4.5, "$y$", INK)

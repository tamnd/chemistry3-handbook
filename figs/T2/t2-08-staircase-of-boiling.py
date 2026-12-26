"""T2, Chapter 8, fig:eqs-staircase-of-boiling. Five trace boilings between the curve and the diagonal."""

from _t2_08 import TRACE, dot, page, square, words

from chb.figlib import FULL, figure


@figure("t2-08-staircase-of-boiling", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve for alpha 2.5. A staircase starts at 0.5 on the diagonal and goes up to the curve and across "
            "to the diagonal five times. The steps get smaller toward the upper right corner.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.5, 1.4, 6.4)
    pts = [g(0.5, 0), g(0.5, 0.5)]
    for a, b in zip(TRACE[:5], TRACE[1:6], strict=True):
        pts += [g(a, b), g(b, b)]
    c.path(pts[:2], color="ink", width=0.9, dash="dashed")
    c.path(pts[1:], color="ink", width=1.4)
    for i, (a, b) in enumerate(zip(TRACE[:3], TRACE[1:4], strict=True)):
        words(c, g(a, b)[0] - 0.12, g(a, b)[1] + 0.2, str(i + 1), pos="left")
    dot(c, g(0.5, 0.5), ring=True)
    words(c, 8.9, 6.6, "in the vapour", colour="mutedtext", pos="right")
    for i in range(5):
        words(c, 8.9, 5.95 - 0.55 * i, f"boiling {i + 1}: {TRACE[i + 1]:.3f}", pos="right")
    c.arrow((9.1, 1.9), (9.1, 2.6), color="ink", width=1.4)
    words(c, 9.75, 2.25, "a boiling", pos="right")
    c.arrow((8.8, 1.3), (9.5, 1.3), color="ink", width=1.4)
    words(c, 9.75, 1.3, "a condensing", pos="right")

"""P4, Chapter 12, fig:cro-lab-walkers. The start, the results of a throw and the end of a game."""

from _p4_12 import A_COL, FULL, HIDDEN, STEPS, page, partner, squares

from chb.figlib import figure

S = 0.62


@figure("p4-12-lab-two-walkers", size=(FULL, 2.2), kind="drawing",
        alt="Three pieces of squared paper. First, A and B in two squares side by side. Second, a walker with four arrows, 1 up, 2 to the right, 3 down, 4 to the "
            "left, and the words 5 and 6 stay. Third, B stands 3 squares to the right of A and 1 square higher, together 4, and the game is over.")
def lab(c):
    page(c, FULL, 2.2)
    y0 = 1.45
    for k, words in enumerate(("the start", "one throw", "the end")):
        x0 = 0.35 + 4.5 * k
        squares(c, x0, y0, 6, 5, S)
        c.text((x0 + 3 * S, 5.1), words)
    at = lambda k, i, j: (0.35 + 4.5 * k + S * (i + 0.5), y0 + S * (j + 0.5))  # noqa: E731
    partner(c, *at(0, 2, 2), "A", 0.25)
    partner(c, *at(0, 3, 2), "B", 0.25)
    c.text((0.35 + 3 * S, 0.95), "a side in common:", size="footnotesize")
    c.text((0.35 + 3 * S, 0.5), "they touch", size="footnotesize")
    x, y = at(1, 2, 2)
    for n, (dx, dy) in STEPS.items():
        if dx or dy:
            c.arrow((x + 0.27 * dx, y + 0.27 * dy), (x + 0.95 * dx, y + 0.95 * dy), color=A_COL, width=1.8)
            c.label((x + 1.25 * dx, y + 1.25 * dy), str(n), pos="center", color=A_COL)
    partner(c, x, y, "A", 0.25)
    c.text((4.85 + 3 * S, 0.95), "5 or 6: stay", size="footnotesize")
    p, q = at(2, 1, 1), at(2, 4, 2)
    c.path([(p[0] + 0.27, p[1]), (q[0], p[1]), (q[0], q[1] - 0.27)], color=HIDDEN, width=1.6)
    for i in range(1, 4):
        c.label((p[0] + S * i, p[1] - 0.24), str(i), pos="center", color=HIDDEN, size="footnotesize")
    c.label((q[0] + 0.22, q[1] - 0.42), "4", pos="center", color=HIDDEN, size="footnotesize")
    partner(c, *p, "A", 0.25)
    partner(c, *q, "B", 0.25)
    c.text((9.35 + 3 * S, 0.95), "3 along and 1 up make 4:", size="footnotesize")
    c.text((9.35 + 3 * S, 0.5), "the game is over", size="footnotesize")

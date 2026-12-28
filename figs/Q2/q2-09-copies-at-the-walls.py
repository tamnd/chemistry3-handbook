"""Q2, Chapter 9, fig:spr-copies. A flat box with its eight copies. A ball that leaves at the right comes in at the left."""

from _q2_09 import BACK, FILL, FULL, GREY, MARK, WARN, arrow, ball, page, rect, words

from chb.figlib import figure


@figure("q2-09-copies-at-the-walls", size=(FULL, 3.1), kind="particles",
        alt="Nine equal square boxes, three by three. The one in the middle has a strong frame and six balls. Each other box has the same six "
            "balls at the same places. One red ball crosses the right wall of the middle box, and its copy comes in through the left wall "
            "at the same height.")
def fig(c):
    page(c, FULL, 3.1)
    s, x0, y0 = 2.3, 3.35, 0.45
    at = [(0.35, 0.45), (1.0, 1.55), (0.5, 1.95), (1.55, 0.6), (1.85, 1.75)]
    for i in range(3):
        for j in range(3):
            mid = i == j == 1
            rect(c, x0 + i * s, y0 + j * s, x0 + (i + 1) * s, y0 + (j + 1) * s, color="ink" if mid else GREY, width=1.8 if mid else 0.6, layer=MARK if mid else BACK)
            for x, y in at:
                ball(c, x0 + i * s + x, y0 + j * s + y, r=0.17, k=0.45 if mid else 0.86, layer=FILL)
    for i in (1, 2):
        ball(c, x0 + i * s - 0.25, y0 + s + 1.15, r=0.17, color=WARN, k=0.7, layer=FILL)
        arrow(c, (x0 + i * s - 0.05, y0 + s + 1.15), (x0 + i * s + 0.62, y0 + s + 1.15), color=WARN, width=1.5)
        ball(c, x0 + i * s + 0.82, y0 + s + 1.15, r=0.17, color=WARN, k=0.2, layer=FILL)
    words(c, 1.6, 4.6, "comes in")
    words(c, 1.6, 4.1, "at the left")
    words(c, 12.0, 4.6, "goes out")
    words(c, 12.0, 4.1, "at the right")

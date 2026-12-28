"""Q2, Chapter 10, fig:irn-summary. The way from a file to a name, for infrared bands and for carbon lines."""

from _q2_10 import EXACT, FULL, GRADIENT, GREY, HYBRID, arrow, page, rect, words

from chb.figlib import figure

ROWS = (("the file", "waves and strengths", "shieldings", HYBRID), ("repair", "one factor", "a reference or a line", GRADIENT),
        ("leave out or mean", "O-H in a crowd, overtones", "O-H, turning CH$_3$, shapes", EXACT), ("compare", "where the candidates differ", "misfit of each candidate", HYBRID))


@figure("q2-10-summary-from-file-to-name", size=(FULL, 3.4), kind="drawing",
        alt="Two columns of four boxes with arrows downward. Infrared: waves and strengths, one factor, leave out OH in a crowd and overtones, compare where the "
            "candidates differ. Carbon lines: shieldings, a reference or a line, leave out OH and take means, the misfit of each candidate. Both end in "
            "one box: the best of a list, with the spread on known molecules.")
def fig(c):
    page(c, FULL, 3.4)
    words(c, 5.4, 8.2, "infrared light")
    words(c, 10.9, 8.2, "carbon lines")
    for i, (head, a, b, hue) in enumerate(ROWS):
        y = 6.7 - 1.5 * i
        words(c, 2.6, y + 0.5, head, color=hue, pos="left")
        for x, s in ((5.4, a), (10.9, b)):
            rect(c, x - 2.55, y, x + 2.55, y + 1.0, color=hue, fill=hue, k=0.92, width=1.0)
            words(c, x, y + 0.5, s)
            arrow(c, (x, y), (x, y - 0.47), color=GREY, width=1.2)
    rect(c, 2.85, 0.6, 13.45, 1.7, color="#000000", fill=GREY, k=0.9, width=1.0)
    words(c, 8.15, 1.15, "the best name of a list, with the spread on known molecules")

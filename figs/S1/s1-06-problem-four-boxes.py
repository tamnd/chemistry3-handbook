"""S1, Chapter 6, fig:flo-problem-four-boxes. Four empty boxes and four things to put in."""

from _s1 import CM, Art, box, page, thing
from _s1_06 import anchor, log

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-problem-four-boxes", size=(FULL, 3.6), kind="drawing",
        alt="At the top are four cards: a log, a large anchor of metal, a pencil and a small stone. Under them is a table with four empty boxes. The columns are floats and sinks, and the rows are heavy and light.")
def problem_four_boxes(c):
    page(c, FULL, 3.6)
    a = Art(c)
    for k in range(4):
        x = 0.05 + 3.37 * k
        a.shape(box(x, 5.75, x + 3.25, 9.05, 0.2), "#FFF6E3", "#C9B99C", 1.2)
        x += 1.62
        if k == 0:
            log(Art(c, (x, 6.85), 0.97))
        elif k == 1:
            anchor(Art(c, (x, 5.95), 1.0))
        elif k == 2:
            thing(Art(c, (x - 0.35, 6.45), 0.72), "pencil", "wood")
        else:
            thing(Art(c, (x, 7.0), 0.45), "stone", "stone")
    for k, word in enumerate(("floats", "sinks")):
        a.word((5.0 + 5.62 * k, 5.05), word)
    for k, word in enumerate(("heavy", "light")):
        a.word((1.05, 3.5 - 2.3 * k), word)
        for i in range(2):
            x, y = 2.25 + 5.62 * i, 2.4 - 2.3 * k
            a.shape(box(x, y, x + 5.5, y + 2.2, 0.2), "#FFFFFF", "#7C8595", 1.4)

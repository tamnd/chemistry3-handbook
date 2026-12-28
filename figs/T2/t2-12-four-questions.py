"""T2, Chapter 12, fig:mbr-four-questions. The four questions before a choice, with what the answers often lead to."""

from _t2 import GREY, MOLECULES, STILL, WATER, box, page, tint, words
from _t2_12 import SALT, first

from chb.figlib import FULL, figure


@figure("t2-12-four-questions", size=(FULL, 3.3), kind="drawing",
        alt="Four boxes on the left with the questions: what differs, how thin is it, how pure must it be, how much of it. From "
            "each an arrow goes to what the answer often leads to on the right.")
def views(c):
    page(c, FULL, 3.3)
    ROWS = [("What differs?", ["the largest difference names", "the first candidate"], WATER),
            ("How thin is it?", ["a trace: hold it on a wall;", "the large part: let it pass"], MOLECULES),
            ("How pure must it be?", ["one good cut: a membrane;", "more plates: a column"], STILL),
            ("How much of it?", ["a lot: a column gets cheaper;", "little: membranes and beds"], SALT)]
    for i, (ask, tell, ink) in enumerate(ROWS):
        y = 7.35 - 2.0 * i
        c.circle((0.75, y), 0.36, color=ink, width=1.2, fill=tint(ink, 0.8))
        words(c, 0.75, y, str(i + 1))
        a = box(c, 3.5, y, 4.3, 1.0, ask, colour=ink, strong=True)
        b = box(c, 10.0, y, 5.9, 1.2, tell, colour=ink)
        c.arrow((5.75, y), (6.95, y), color=ink, width=1.5)
        if i < 3:
            c.arrow((3.5, y - 0.6), (3.5, y - 1.4), color=GREY, width=1.0)

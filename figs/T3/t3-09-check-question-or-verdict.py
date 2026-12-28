"""T3, Chapter 9, fig:dlt-check-question-or-verdict. Four short sentences, each with two boxes to tick: is it a question (ask on)
or a verdict (settled)? For the reader to mark."""

from _t3 import GREY, page, words
from chb.figlib import figure


@figure("t3-09-check-question-or-verdict", size=(5.3, 2.5), kind="drawing",
        alt="A small table. Four rows, one short sentence each about what a tool has said. Two columns at the right, headed question "
            "and verdict, each an empty box for the reader to tick which kind the sentence is.")
def check(c):
    page(c, 5.3, 2.5)
    rows = ["the formula holds a flagged shape",
            "a person looked and found no harm",
            "the rule has fired on this molecule",
            "the molecule was made and tested in full"]
    cols = ["question", "verdict"]
    x0, pitch, half = 8.6, 2.6, 0.35
    for j, t in enumerate(cols):
        words(c, x0 + j * pitch, 5.9, t, size="small")
    for i, row in enumerate(rows):
        y = 5.1 - 1.2 * i
        words(c, 0.4, y, row, pos="right")
        for j in range(2):
            cx = x0 + j * pitch
            c.rounded_rect(cx - half, y - half, cx + half, y + half, 0.08, color=GREY, width=0.9)

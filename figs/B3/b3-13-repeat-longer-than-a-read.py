"""B3, Chapter 13, fig:sqc-repeat. Two orders of the pieces around a repeat R, and their short reads, which are the same. A long read decides."""

from _b3 import GREY, RIGHT
from _b3_01 import words
from _b3_12 import page
from _b3_13 import row
from chb.figlib import FULL, figure


@figure("b3-13-repeat-longer-than-a-read", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Two long bars. The first one has the pieces A, R, B, R, C, R, D, and the second one A, R, C, R, B, R, D; the three pieces R are grey and alike. Between them lies one heap of short snips with arrows to both texts and an equals sign. Below, one long read goes from B through R into C; it has a check mark for the first text and a cross for the second.")
def repeat(c):
    page(c, FULL, 3.0)
    x = 1.7
    row(c, x, 6.6, "ARBRCRD")
    row(c, x, 2.75, "ARCRBRD")
    words(c, 0.2, 6.6, "text 1", "right")
    words(c, 0.2, 2.75, "text 2", "right")
    snips = [("A", "R"), ("R", "B"), ("B", "R"), ("R", "R"), ("R", "C"), ("C", "R"), ("R", "R"), ("R", "D")]
    for k, (a, b) in enumerate(snips):
        u, v = 2.4 + 1.12 * k, 4.95 - 0.5 * (k % 2)
        row(c, u, v, a + b, 0.34, {a: 0.42, b: 0.42}, signs=False)
    words(c, 0.2, 4.7, "short reads", "right")
    c.arrow((6.4, 5.3), (6.4, 6.1), color=GREY, width=1.3)
    c.arrow((6.4, 4.1), (6.4, 3.25), color=GREY, width=1.3)
    words(c, 11.35, 4.7, "the same heap", "right")
    row(c, 4.0, 1.1, "BRC", 0.45, {"B": 0.6, "R": 1.6, "C": 0.6})
    words(c, 0.2, 1.1, "a long read", "right")
    words(c, 7.3, 1.1, "B, then R, then C: only text 1 has this", "right", RIGHT)

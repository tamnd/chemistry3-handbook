"""B3, Chapter 1, fig:tfp-problem-unknown. Six invented tests on one substance. The answer is RNA."""

from _b3 import cross, hook, note, page
from _b3_01 import words
from chb.figlib import FULL, figure

ROWS = (("Does it hold phosphorus?", None, "yes"), ("Does it hold sulfur?", None, "no"), ("with pure enzymes for protein", True, "the liquid works"),
        ("with a pure enzyme for RNA", False, "the liquid stops"), ("with a pure enzyme for DNA", True, "the liquid works"), ("after an hour in weak base", False, "the liquid stops"))


@figure("b3-01-problem-an-unknown-substance", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table with six tests. Phosphorus: yes. Sulfur: no. Enzymes for protein: it works. Enzyme for RNA: it stops. Enzyme for DNA: it works. Weak base: it stops.")
def problem_an_unknown_substance(c):
    page(c, FULL, 2.35)
    top, line = 5.6, 0.78
    words(c, 1.6, top, "test", "right", "mutedtext")
    words(c, 8.6, top, "result", "right", "mutedtext")
    c.segment((1.3, top - 0.32), (12.6, top - 0.32), width=1.0)
    for j, (test, good, seen) in enumerate(ROWS):
        y = top - (j + 0.92) * line
        words(c, 1.6, y, test, "right")
        if good is not None:
            (hook if good else cross)(c, 8.2, y, 0.17 if good else 0.14)
        words(c, 8.6, y, seen, "right")
        c.segment((1.3, y - line / 2), (12.6, y - line / 2), color="#D5D9DE", width=0.6)
    note(c, 13.4, 0.22)

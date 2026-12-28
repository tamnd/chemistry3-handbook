"""B3, Chapter 3, fig:pkg-check-fewer. Four rings of the same length: A passes over itself once, B never, C four times, D twice, all with the hand of missing turns."""

from _b3 import DNA, page
from _b3_01 import words
from _b3_03 import ring_of, tangle
from chb.figlib import FULL, figure


@figure("b3-03-check-which-has-fewer", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four closed lines of the same length, A to D. A passes over itself once, B is an open ring, C passes over itself four times and is slim, and D passes over itself twice.")
def fewer(c):
    page(c, FULL, 2.35)
    for name, k, x, y, high in (("A", 1, 3.4, 4.6, 0.72), ("B", 0, 10.1, 4.6, 0.5), ("C", 4, 3.4, 1.35, 0.2), ("D", 2, 10.1, 1.35, 0.42)):
        marks = tangle(c, [(ring_of(k, 9.2, high), DNA)], lambda p, x=x, y=y: (x + p[0], y + p[1]), width=2.8, gap=0.17 if k < 3 else 0.11)
        if [m[-1] for m in marks] != [-1] * k:
            raise ValueError("the coil has a wrong hand")
        words(c, x - 2.85, y, rf"\textbf{{{name}}}")

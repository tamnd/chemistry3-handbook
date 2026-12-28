"""B3, Chapter 9, fig:rbs-many. Five ribosomes on one message; the chain of each one is longer the farther it has come."""

from _b3 import GREY, RNA, note, page
from _b3_01 import words
from _b3_09 import ONE, small
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-09-many-at-once", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A message from its 5 prime end at the left to its 3 prime end at the right, with five ribosomes on it. The chains get longer from left to right: 2, 5, 8, 11 and 14 balls.")
def many(c):
    page(c, FULL, 2.35)
    y, s = 0.95, 0.4
    for k in range(5):
        small(c, 1.75 + 2.5 * k, y, s, {"P": ONE}, (), chains=[("P", [ONE] + [GREY] * (3 * k + 1))])
    c.segment((0.45, y), (13.0, y), color=RNA, width=2.4)
    end(c, 0.35, y + 0.05, "5", "left")
    end(c, 13.1, y + 0.05, "3", "right")
    for a, b in ((1.75, 4.25),):
        c.arrow((a, 0.3), (b, 0.3), color="#475569", width=1.0, both=True)
    words(c, 4.45, 0.3, "80 letters", "right")
    c.arrow((8.2, 0.3), (10.6, 0.3), color="#475569", width=1.4)
    words(c, 10.8, 0.3, "all walk this way", "right")
    note(c, 7.0, 5.5, "a drawing, not to scale")

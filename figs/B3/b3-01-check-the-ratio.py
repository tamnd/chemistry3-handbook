"""B3, Chapter 1, fig:tfp-check-ratio. Three samples on the line of fig:tfp-ratio. A is pure within the reading, B has the ratio 1.90, C is RNA. Invented for this page."""

from _b3 import PROTEIN, RNA, note, page
from _b3_01 import words
from _b3_01_ratio import frame, ratio
from chb.figlib import FULL, figure


@figure("b3-01-check-the-ratio", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="The line from 1.67 at no protein to 2.07 at twenty percent. Sample B has the ratio 1.90, and a broken line goes from there to the line. Samples A and C both lie at the ratio of pure DNA.")
def check_the_ratio(c):
    page(c, FULL, 2.55)
    at = frame(c, 4.55)
    y = at(0, 1.90)[1]
    c.segment((1.5, y), (13.0, y), color=PROTEIN, width=1.2, dash="dashed")
    words(c, 2.2, y + 0.25, "sample B: 1.90", "right", PROTEIN)
    y = at(0, ratio(0))[1]
    c.circle((1.5, y), 0.12, fill="white", color=PROTEIN, width=1.6)
    words(c, 2.6, y - 0.13, "sample A: 1.67", "right", PROTEIN)
    c.circle((6.6, y), 0.12, fill="white", color=RNA, width=1.6)
    words(c, 6.85, y, "sample C, pure RNA: 1.67", "right", RNA)
    note(c, 13.4, 6.2)

"""T3, Chapter 8, fig:dgr-look-here-first. A molecule, a place and a clock, joined in one sentence."""

from _t3 import GREY, RIGHT, WATER, arrow, box, page, says, words
from _t3_08 import clock, head, mud, tail, water

from chb.figlib import FULL, figure


@figure("t3-08-look-here-first", size=(FULL, 2.9), kind="drawing",
        alt="Three pictures in a row: a washing molecule, a river with the words 20 degrees, and a clock. Under them is one "
            "sentence with three parts: this tail, in a river at 20 degrees, half gone in five days.")
def views(c):
    page(c, FULL, 2.9)
    p = head(c, 1.75, 5.3, s=0.32, width=1.2)
    pts = tail(c, p[0] + 0.25, 5.3, 9, step=0.24, rise=0.09, width=1.3)
    c.segment(p, pts[0], width=1.3)
    words(c, 2.3, 6.8, "1   the molecule", colour=RIGHT)
    water(c, 5.0, 8.5, 4.5, 5.7)
    mud(c, 5.0, 8.5, 4.1, 4.5)
    words(c, 6.75, 5.1, "20 °C, with air")
    words(c, 6.75, 6.8, "2   the place", colour=WATER)
    clock(c, 11.2, 5.2, 0.95, 5 / 28)
    words(c, 11.2, 6.8, "3   the clock", colour=GREY)
    for x, a in ((2.3, RIGHT), (6.75, WATER), (11.2, GREY)):
        arrow(c, [(x, 3.7), (x, 2.75)], colour=a, width=1.5)
    box(c, 6.73, 2.1, 12.6, 1.1, "", GREY)
    words(c, 2.3, 2.1, "\\textit{Of this substance}")
    words(c, 6.75, 2.1, "\\textit{in a river at 20 °C}")
    words(c, 11.0, 2.1, "\\textit{one half goes in 5 days.}")
    words(c, 6.73, 0.9, "Take one part away, and the sentence says nothing.", colour="mutedtext")

"""E1, Chapter 4, fig:sun-use. The cream of the laboratory and the cream that people put on, in mg on a square centimetre."""

from _e1_04 import CREAM, CREAMFILL, page, quad, say

from chb.figlib import FULL, figure

LAB = 2.0


@figure("e1-04-how-much-people-use", size=(FULL, 2.3), kind="graph",
        alt="Four lying bars. The laboratory uses 2.0 milligrams on a square centimetre. People use about 1 in one paper, 0.39 to 1.0 in a review, and about 0.5 on a beach in a third paper.")
def use(c):
    page(c, FULL, 2.3)
    x0, k = 5.6, 3.1
    for v in (0, 0.5, 1, 1.5, 2):
        c.segment((x0 + k * v, 0.95), (x0 + k * v, 5.1), color="muted", width=0.5)
        say(c, x0 + k * v, 0.6, f"{v:g}")
    say(c, x0 + k, 0.15, "mg on each square centimetre")
    for y, name, a, b, t in ((4.6, "the laboratory", LAB, LAB, "2.0"), (3.6, "people, Teramura 2012", 1.0, 1.0, "about 1"), (2.6, "people, Petersen 2014", 0.39, 1.0, "0.39 to 1.0"), (1.6, "people, Faurschou 2007", 0.5, 0.5, "about 0.5")):
        say(c, 0.2, y, name, pos="right")
        quad(c, x0, y - 0.3, x0 + k * b, y + 0.3, fill="white" if a < b else CREAMFILL, colour=CREAM)
        if a < b:
            quad(c, x0, y - 0.3, x0 + k * a, y + 0.3, fill=CREAMFILL, colour=CREAM)
        say(c, x0 + k * b + 0.15, y, t, pos="right")
    say(c, 0.2, 5.55, "What the number on the label asks for, and what lies on the skin", "mutedtext", "right")

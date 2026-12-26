"""B2, Chapter 13, check flow."""

from _b2_13 import GREY, page, words
from _b2_ideas import box, link

from chb.figlib import FULL, figure

H = 1.9


@figure("b2-13-check-flow", size=(FULL, H), kind="drawing",
        alt="A road from A to B with the flux 8. At B it divides: 5 go to C, and a question mark goes to D. From C an arrow with a question mark leads to 2 E.")
def f(c):
    page(c, FULL, H)
    a, b, x, d, e = (box(c, u, v, 1.2 if t != "2 E" else 1.4, 0.8, t, GREY) for u, v, t in ((1.1, 2.4, "A"), (4.6, 2.4, "B"), (8.4, 3.7, "C"), (8.4, 1.1, "D"), (12.2, 3.7, "2 E")))
    link(c, a, b, "8", colour="ink", width=2.4)
    link(c, b, x, "5", width=1.7)
    link(c, b, d, "?", side=-1, width=1.4)
    link(c, x, e, "?", width=1.7)
    words(c, 13.2, 0.4, "mmol for each litre and hour", "mutedtext", pos="left")

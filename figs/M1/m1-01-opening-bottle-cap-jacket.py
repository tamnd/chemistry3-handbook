"""M1, Chapter 1, fig:btl-opening. A bottle, its cap and a fleece jacket."""

from _m1_01 import bottle, cap, jacket, lines, page, words

from chb.figlib import FULL, figure


@figure("m1-01-opening-bottle-cap-jacket", size=(FULL, 2.55), kind="drawing",
        alt="A table with three things: a clear drink bottle without its cap, a blue cap with ridges, and a brown fleece jacket. Words under them say clear and hard, a little waxy, and soft and warm.")
def opening(c):
    page(c, FULL, 2.55)
    c.rounded_rect(0.2, 1.15, 13.25, 1.4, 0.05, fill="#D9C7A8", color="muted", width=0.8)
    bottle(c, 2.2, 1.42, 1.85, cap=None)
    cap(c, 5.6, 1.42, 1.5)
    jacket(c, 10.4, 1.42, 1.9)
    for x, t in ((2.2, "clear and hard"), (5.6, "a little waxy"), (10.4, "soft and warm")):
        words(c, x, 0.75, t)
    lines(c, 5.6, 4.6, ["Which two are", "the same substance?"], "accent")

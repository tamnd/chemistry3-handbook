"""T1, Chapter 4, Section 1. fig:rxb-made-and-used. The box with the two terms that no pipe carries."""

from _t1 import arrow, dotted_box, page, tint, words
from _t1_04 import GAS, react

from chb.figlib import FULL, figure

H = 2.6
IN = {"N2": 100, "H2": 240, "NH3": 0}
OUT = react(IN, (20, {"N2": -1, "H2": -3, "NH3": 2}))
assert IN["H2"] == OUT["H2"] + 60 and OUT["NH3"] == 40


@figure("t1-04-made-and-used", size=(FULL, H), kind="drawing",
        alt="A box with a dotted line round it. From the left 240 moles of hydrogen come in by a pipe. To the right 180 moles of hydrogen and 40 moles of ammonia go out by a pipe. Inside the line the arrow of the hydrogen splits, and 60 moles end at the words used up. From the words made begins an arrow with 40 moles of ammonia.")
def way(c):
    page(c, FULL, H)
    c.path([(3.6, 0.95), (9.9, 0.95), (9.9, 5.6), (3.6, 5.6)], closed=True, width=1.0, fill=tint("#6B7280", 0.93))
    dotted_box(c, 3.2, 0.55, 10.3, 6.0)
    h, a = GAS["H2"], GAS["NH3"]
    arrow(c, [(1.6, 4.6), (12.0, 4.6)], colour=h, width=2.6)
    arrow(c, [(5.0, 4.6), (5.6, 3.55)], colour=h, width=1.6)
    c.rounded_rect(5.15, 2.6, 7.55, 3.4, 0.12, color=h, width=0.8, fill=tint(h, 0.85))
    words(c, 6.35, 3.0, "used up: 60")
    c.rounded_rect(5.15, 1.35, 7.55, 2.15, 0.12, color=a, width=0.8, fill=tint(a, 0.85))
    words(c, 6.35, 1.75, "made: 40")
    arrow(c, [(7.65, 1.75), (12.0, 1.75)], colour=a, width=2.0)
    words(c, 1.5, 4.6, ["240", "hydrogen"], pos="left")
    words(c, 12.1, 4.6, "180", pos="right")
    words(c, 12.1, 1.75, "40", pos="right")
    words(c, 11.3, 5.05, "hydrogen")
    words(c, 11.35, 2.2, "ammonia")
    words(c, 1.6, 1.4, ["mol in", "one second"], colour="mutedtext")

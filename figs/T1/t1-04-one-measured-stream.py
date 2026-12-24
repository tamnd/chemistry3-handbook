"""T1, Chapter 4, Section 2. fig:rxb-one-measured-stream. One meter behind the box, and what follows from it."""

from _t1 import SUGAR, arrow, dotted_box, page, tint, words
from _t1_04 import react

from chb.figlib import FULL, figure

H = 2.7
FEED = {"N2": 100, "H2": 240, "NH3": 0}
OUT = react(FEED, (40 / 2, {"N2": -1, "H2": -3, "NH3": 2}))
assert (OUT["N2"], OUT["H2"], OUT["NH3"]) == (80, 180, 40)


def cell(c, x, y, text, measured=False):
    c.rounded_rect(x - 0.55, y - 0.32, x + 0.55, y + 0.32, 0.1, color=SUGAR if measured else "muted", width=1.6 if measured else 0.8,
                   fill="white" if measured else tint("#1F6FB8", 0.85))
    words(c, x, y, text)


@figure("t1-04-one-measured-stream", size=(FULL, H), kind="drawing",
        alt="A box with a dotted line round it. In: 100 nitrogen and 240 hydrogen. Behind the box a round meter on the pipe shows 40 for the ammonia. From this number a thin arrow goes to the extent, 20, and from there to the two pale boxes with computed numbers: 80 nitrogen and 180 hydrogen.")
def way(c):
    page(c, FULL, H)
    c.path([(3.55, 3.7), (6.0, 3.7), (6.0, 5.7), (3.55, 5.7)], closed=True, width=1.0, fill=tint("#6B7280", 0.88))
    words(c, 4.78, 4.7, ["the box", "for ammonia"])
    dotted_box(c, 3.2, 3.35, 6.35, 6.05)
    arrow(c, [(2.3, 4.7), (3.5, 4.7)], width=1.8)
    arrow(c, [(6.05, 4.7), (13.0, 4.7)], width=1.8)
    words(c, 2.2, 4.7, ["100 nitrogen", "240 hydrogen"], pos="left")
    c.circle((8.0, 5.55), 0.62, width=1.4, fill="white")
    c.segment((8.0, 4.93), (8.0, 4.7), width=1.4)
    words(c, 8.0, 5.55, "40", size="large")
    words(c, 8.8, 5.75, "one meter, for ammonia", pos="right")
    words(c, 13.1, 4.3, "flows in mol/s", pos="left", colour="mutedtext")
    y = 1.5
    cell(c, 8.0, 3.4, "40", True)
    c.arrow((8.0, 4.6), (8.0, 3.78), color="muted", width=0.8)
    c.rounded_rect(4.6, y - 0.4, 6.9, y + 0.4, 0.1, color="muted", width=0.8, fill=tint("#1F6FB8", 0.85))
    words(c, 5.75, y, "extent 20")
    c.arrow((7.4, 3.2), (6.2, y + 0.5), color="muted", width=0.8)
    words(c, 6.0, 2.6, "divided by 2", colour="mutedtext", pos="left")
    for x, t, n, why in ((9.2, "80", "nitrogen", r"$100-20$"), (11.8, "180", "hydrogen", r"$240-3\times20$")):
        cell(c, x, y, t)
        words(c, x, y + 0.65, n)
        words(c, x, y - 0.65, why, colour="mutedtext")
    c.arrow((7.0, y), (8.55, y), color="muted", width=0.8)
    c.arrow((9.85, y), (11.15, y), color="muted", width=0.8)

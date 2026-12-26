"""T1, Chapter 3, Section 4. The count for the syrup: a ring for each number."""

from _t1 import arrow, page, tint, words
from _t1_02 import card
from _t1_03 import FILL, GREY

from chb.figlib import FULL, figure

H = 2.5
STREAMS = {"juice": (("1000 kg", True), ("15 percent sugar", True)), "syrup": (("how much?", False), ("65 percent sugar", True)), "steam": (("how much?", False),)}
ALL = [k for s in STREAMS.values() for _, k in s]
assert (len(ALL), sum(ALL), len(ALL) - sum(ALL) - 2) == (5, 3, 0)


def ring(c, x, y, known):
    c.circle((x, y), 0.17, width=1.3, fill=GREY if known else "white")


@figure("t1-03-count-by-hand", size=(FULL, H), kind="drawing",
        alt="The evaporator with three streams and a ring for each number. Juice: two filled rings, 1000 kg and 15 percent sugar. Syrup: an empty ring for how much, and a filled ring for 65 percent sugar. Steam: one empty ring for how much. A card at the bottom says: 5 rings, 3 filled, 2 empty, and 2 empty minus 2 balances is 0.")
def way(c):
    page(c, FULL, H)
    x, y = 6.6, 3.5
    c.path([(x - 1.15, y - 0.6), (x + 1.15, y - 0.6), (x + 1.15, y + 0.6), (x - 1.15, y + 0.6)], closed=True, width=1.1, fill=tint(GREY, 0.88), layer=FILL)
    words(c, x, y, "evaporator")
    arrow(c, [(1.0, y), (x - 1.15, y)], width=1.4)
    arrow(c, [(x + 1.15, y), (12.6, y)], width=1.4)
    arrow(c, [(x, y + 0.6), (x, 6.1)], "gone", width=1.4)
    for x0, y0, name in ((1.1, y, "juice"), (8.6, y, "syrup"), (6.95, 5.35, "steam")):
        words(c, x0 - 0.1, y0 + 0.35 if name != "steam" else y0 + 0.55, name, pos="right", colour="mutedtext")
        for k, (t, known) in enumerate(STREAMS[name]):
            v = y0 - 0.45 - 0.5 * k if name != "steam" else y0
            ring(c, x0 + 0.15, v, known)
            words(c, x0 + 0.4, v, t, pos="right")
    card(c, 0.9, 0.2, 12.6, 1.65)
    words(c, 1.3, 1.2, "5 rings, 3 filled, 2 empty", pos="right")
    words(c, 1.3, 0.65, "2 substances give 2 balances", pos="right")
    words(c, 10.2, 0.92, "$f=2-2=0$", size="large")

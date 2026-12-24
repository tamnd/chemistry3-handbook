"""T1, Chapter 5, Summary. The loop with the four steps of the chapter at their places."""

from _t1 import GONE, ROUND, dotted_box, page, words
from _t1_05 import loop

from chb.figlib import FULL, figure

H = 3.3
RED = "#D9480F"


def step(c, x, y, n, colour=RED):
    c.circle((x, y), 0.27, color=colour, width=1.4, fill="white", layer=3)
    words(c, x, y, str(n), colour=colour)


@figure("t1-05-summary-loop", size=(FULL, H), kind="drawing",
        alt="The loop: fresh feed, mixing point, reactor, box that parts, split, recycle, product and purge. 1: a dotted line round the whole, begin here. 2: at the mixing point, check here. 3: at the recycle, ask what piles up. 4: at the purge, a small way out.")
def way(c):
    page(c, FULL, H)
    y = 4.6
    loop(c, y, up=1.6, down=1.2, numbers=(), x={"in": 0.3, "mix": 3.1, "react": 5.4, "part": 8.2, "split": 10.4, "out": 13.1})
    dotted_box(c, 1.75, 2.95, 11.55, 7.2)
    step(c, 1.75, 7.0, 1)
    words(c, 2.15, 7.65, "begin at the line that the loop does not cross", pos="right", gap=0, colour=RED)
    step(c, 2.55, y + 0.5, 2)
    words(c, 2.0, y - 1.0, "check here", pos="right", gap=0, colour=RED)
    step(c, 6.8, y + 1.6, 3, ROUND)
    words(c, 6.8, y + 2.1, "ask what piles up", colour=ROUND)
    step(c, 12.3, y + 0.5, 4, GONE)
    words(c, 12.45, y - 0.55, ["a small", "way out"], colour=GONE)
    words(c, 0.95, y + 0.35, "feed")
    words(c, 8.2, y - 2.05, "product", colour="#0F766E")
    words(c, 6.73, 1.55, "one pass uses little, the whole plant uses much")
    words(c, 6.73, 0.95, "purge = what comes in and does not react, divided by its share in the purge")

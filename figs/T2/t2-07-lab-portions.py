"""T2, Chapter 7, fig:hxr-lab-portions. The two runs with cups that stand in cups."""

from _t2_07 import COLD, FULL, GREY, HEAT, STEEL, arrow, cup, figure, page, rect, words


def pair(c, x, y, inner, outer, warm="W", cold="C"):
    """A slim cup with warm water in a wide cup with cold water."""
    cup(c, x, y, 2.3, 1.75, COLD, level=0.72, paper=False)
    rect(c, x + 0.55, y + 0.06, x + 1.75, y + 1.32, colour=None, fill=HEAT, k=0.7, width=0)
    c.path([(x + 0.55, y + 2.05), (x + 0.55, y + 0.06), (x + 1.75, y + 0.06), (x + 1.75, y + 2.05)], color=STEEL, width=1.4)
    words(c, x + 1.15, y + 0.7, inner)
    words(c, x + 0.28, y + 0.45, outer)


@figure("t2-07-lab-portions", size=(FULL, 3.5), kind="apparatus",
        alt="Top left, run 1: one slim cup W with warm water stands in one wide cup C with cold water. Below, run 2 in three rounds. Round one: W1 in C1. "
            "Round two: W2 in C1 and W1 in C2. Round three: W2 in C2. All cups are open and stand on a tray.")
def views(c):
    page(c, FULL, 3.5)
    words(c, 0.5, 8.4, "run 1: one meeting with 200 g and 200 g", pos="right")
    pair(c, 1.0, 5.75, "W", "C")
    words(c, 4.0, 6.6, ["red: the slim cup with warm water, at most 45 °C", "blue: the wide cup with cold water", "5 minutes, stir gently with a spoon"], pos="right", colour="mutedtext")
    c.path([(0.6, 5.95), (0.75, 5.68), (3.55, 5.68), (3.7, 5.95)], color=GREY, width=2.0)
    words(c, 0.5, 4.75, "run 2: three rounds with 100 g in each cup", pos="right")
    for x, title, pairs in ((0.4, "round one", (("W1", "C1"),)), (4.2, "round two", (("W2", "C1"), ("W1", "C2"))), (10.4, "round three", (("W2", "C2"),))):
        w = 2.65 * len(pairs)
        c.path([(x, 1.7), (x + 0.12, 1.43), (x + w + 0.1, 1.43), (x + w + 0.22, 1.7)], color=GREY, width=2.0)
        for i, (a, b) in enumerate(pairs):
            pair(c, x + 0.27 + 2.6 * i, 1.5, a, b)
        words(c, x + w / 2 + 0.1, 0.95, title)
    for a in (3.35, 9.75):
        c.arrow((a, 2.5), (a + 0.65, 2.5), color="ink", width=1.4)
    words(c, 0.5, 0.3, "an adult draws the warm water and is there all the time", pos="right", colour="mutedtext")

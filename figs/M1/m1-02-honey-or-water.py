"""M1, Chapter 2, fig:gnt-honey. Two solutions that run down a glass plate."""

from _m1_02 import CHAIN, FULL, GREY, INK, LIQUID, SMALL, bold, figure, frame, hexa, page, places, say, snake


@figure("m1-02-honey-or-water", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two upright glass plates with a stripe of liquid that runs down. Left: a solution with small molecules has run far down. Right: a solution with long chains has come only a third of the way. A mark shows the front of each.")
def honey(c):
    page(c, FULL, 2.55)
    for x, ink, words, low in ((0.6, SMALL, "small molecules", 0.85), (7.5, CHAIN, "long chains", 3.65)):
        frame(c, x, 0.2, x + 2.6, 5.8, GREY, "#FAFBFC", 1.2)
        c.polygon([(x + 0.55, 5.6), (x + 2.05, 5.6), (x + 1.95, low + 0.45), (x + 1.7, low + 0.1), (x + 1.3, low), (x + 0.9, low + 0.1), (x + 0.65, low + 0.45)], color="#8FB8D4", fill=LIQUID, width=1.0)
        c.segment((x - 0.25, low), (x + 2.85, low), color=INK, width=1.1, dash="dashed")
        say(c, x + 1.3, 6.2, bold(words), color=ink)
    for x, y in places(3, (1.35, 1.6, 2.45, 5.35), 12, 0.42):
        hexa(c, x, y, 0.12)
    snake(c, 8.3, 5.25, 21, 5, 0.25, 0.3, 0.08)
    say(c, 3.65, 0.85, ["here after", "one minute"], pos="right", color=GREY)
    say(c, 10.55, 3.65, ["here after", "one minute"], pos="right", color=GREY)

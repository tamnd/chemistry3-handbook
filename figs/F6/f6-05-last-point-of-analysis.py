"""F6, Chapter 5, fig:tpo-last-point. Two bodies come apart, and their parts do not come apart any more: the last point of 1789."""

from _f6_05 import FULL, GREY, INK, METAL, RED, SOURCE, card, figure, page, say


@figure("f6-05-last-point-of-analysis", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two rows. Above: a red powder with arrows to a liquid metal and to oxygen. Under it: fixed air with arrows to charcoal "
            "and to oxygen. Behind the four products stands a dashed line from top to bottom, the reach of the tools of 1789. "
            "Behind the line are four question marks, and an arrow says that the line can move.")
def last_point_of_analysis(c):
    page(c, FULL, 2.45)
    LINE = 10.05
    for y, start, colour, parts in ((4.55, ["red", "powder"], RED, (("liquid metal", METAL), ("oxygen", SOURCE))),
                                    (1.7, ["fixed air"], GREY, (("charcoal", INK), ("oxygen", SOURCE)))):
        card(c, 0.3, y - 0.6, 3.1, y + 0.6, colour, k=0.85)
        say(c, 1.7, y + 0.23 * (len(start) - 1), start, size="normalsize", lead=0.5)
        for s, (word, ink) in zip((1, -1), parts, strict=True):
            v = y + 0.68 * s
            c.arrow((3.25, y + 0.12 * s), (5.55, v), color=INK, width=1.6)
            card(c, 5.75, v - 0.42, 9.3, v + 0.42, ink, k=0.88)
            say(c, 7.52, v, word, size="normalsize")
            c.segment((9.4, v), (LINE - 0.12, v), color=GREY, width=1.0)
            say(c, LINE + 0.45, v, "?", color=GREY, size="normalsize")
    c.segment((LINE, 0.3), (LINE, 5.95), color=INK, width=1.6, dash="dashed")
    say(c, 11.0, 5.6, ["the reach of", "the tools", "of 1789"], pos="right", lead=0.46)
    c.arrow((LINE + 0.1, 3.12), (LINE + 1.0, 3.12), color=SOURCE, width=1.8)
    say(c, LINE + 1.15, 3.12, "it can move", pos="right", color=SOURCE)

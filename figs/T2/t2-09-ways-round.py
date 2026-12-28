"""T2, Chapter 9, fig:dst-ways-round. Three ideas for a walk round an azeotrope."""

from _t2_09 import FEED, FULL, GREY, LIQUID, MARK, MOLECULES, UPPER, VAPOUR, page, rect, tint, tower, words

from chb.figlib import figure


def post(c, x, y, w, h, name):
    """A small tower with its name above."""
    tower(c, x, y, w, h, 5, vapours=False, drop=False, chan=0.12, lip=0.13)
    words(c, x + w / 2, y + h + 0.55, name)


@figure("t2-09-ways-round", size=(FULL, 3.3), kind="drawing",
        alt="Three pictures. First two towers, one at low and one at high pressure, that send their tops to each other. Then two towers, where a "
            "third substance goes into the first and comes back from the second. Last a skin with small holes that lets one kind of particles pass.")
def views(c):
    page(c, FULL, 3.3)
    for x, t in ((2.15, "two pressures"), (6.75, "a third substance"), (11.35, "a skin")):
        words(c, x, 8.0, t)
    for x in (4.45, 9.0):
        c.segment((x, 0.3), (x, 8.1), color="#E5E7EB", width=0.8)
    # two towers at two pressures: the tops change places
    for x, n in ((0.7, "low"), (2.75, "high")):
        post(c, x, 2.6, 0.75, 3.0, n)
    c.path([(1.45, 5.1), (2.1, 5.1), (2.1, 4.3), (2.75, 4.3)], color=VAPOUR, width=1.5, arrow="->")
    c.path([(2.75, 3.4), (1.45, 3.4)], color=VAPOUR, width=1.5, arrow="->")
    c.arrow((0.05, 4.3), (0.7, 4.3), color=FEED, width=1.5)
    for x, t in ((1.075, "pure A"), (3.125, "pure B")):
        c.arrow((x, 2.4), (x, 1.6), color=LIQUID, width=1.5)
        words(c, x, 1.25, t, colour=LIQUID)
    # a third substance goes round
    for x in (5.35, 7.4):
        post(c, x, 2.6, 0.75, 3.0, "")
    c.arrow((4.7, 4.0), (5.35, 4.0), color=FEED, width=1.5)
    c.path([(5.725, 5.8), (5.725, 6.4)], color=VAPOUR, width=1.5, arrow="->")
    words(c, 5.725, 6.75, "pure A", colour=VAPOUR)
    c.path([(7.775, 5.8), (7.775, 6.4)], color=VAPOUR, width=1.5, arrow="->")
    words(c, 7.775, 6.75, "pure B", colour=VAPOUR)
    c.path([(5.725, 2.4), (5.725, 2.0), (6.75, 2.0), (6.75, 4.0), (7.4, 4.0)], color=LIQUID, width=1.5, arrow="->")
    c.path([(7.775, 2.4), (7.775, 1.4), (4.95, 1.4), (4.95, 5.0), (5.35, 5.0)], color="#9D174D", width=1.5, arrow="->")
    words(c, 6.6, 0.95, "the third one goes round", colour="#9D174D")
    # a skin with small holes
    rect(c, 9.5, 2.0, 13.1, 6.4, colour="ink", width=1.4)
    x = 11.3
    for i in range(11):
        c.segment((x, 2.0 + 0.4 * i + 0.09), (x, 2.0 + 0.4 * i + 0.31), color=UPPER, width=3.0, layer=MARK)
    for p in ((9.9, 5.8), (10.6, 5.5), (10.0, 4.8), (10.8, 4.5), (9.9, 3.8), (10.5, 3.3), (10.0, 2.6), (10.85, 2.5)):
        c.circle(p, 0.2, fill=tint(MOLECULES, 0.35), color=MOLECULES, width=1.0)
    for p in ((10.35, 6.05), (10.4, 4.35), (10.3, 2.95), (11.9, 5.6), (12.5, 4.9), (11.8, 4.1), (12.7, 3.7), (12.0, 2.9), (12.6, 2.4)):
        c.circle(p, 0.085, fill=tint(VAPOUR, 0.3), color=VAPOUR, width=0.9)
    c.arrow((10.95, 3.8), (11.7, 3.8), color=VAPOUR, width=1.4)
    words(c, x, 1.4, "another property sorts", colour=GREY)

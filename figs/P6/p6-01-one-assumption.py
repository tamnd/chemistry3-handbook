"""P6, Chapter 1, fig:thr-one-assumption. The assumption of the volume on a card: what it says and what it does not say."""

from _p6_01 import ENERGY, FACTOR, FULL, GREY, page, words

from chb.figlib import figure


@figure("p6-01-one-assumption", size=(FULL, 2.6), kind="map",
        alt="A card with two columns. What it says: the sample is closed, it was left in peace for long enough, "
            "and then each way has the same chance. What it does not say: each distribution has the same chance, "
            "the sample visits every way, a sample that trades energy has equal ways, and how long is long enough.")
def f(c):
    page(c, FULL, 2.6)
    c.rounded_rect(0.2, 0.3, 13.0, 6.3, 0.2, width=1.1)
    c.segment((6.3, 0.6), (6.3, 6.0), color=GREY, width=0.8)
    words(c, 3.25, 5.7, "It says", color=FACTOR)
    words(c, 9.65, 5.7, "It does not say", color=ENERGY)
    for i, s in enumerate(("The sample is closed.", "It had long enough to settle.", "Then each *way* has the".replace("*", ""), "same chance.")):
        y = 4.75 - 0.9 * i if i < 3 else 2.4
        if i < 3:
            c.path([(0.6, y), (0.72, y - 0.14), (0.95, y + 0.17)], color=FACTOR, width=1.6)
        words(c, 1.2, y, s, pos="right")
    for i, s in enumerate(("Each distribution has the same chance.", "The sample visits each of its ways.", "It holds when energy is traded.", "How long is long enough.")):
        y = 4.75 - 0.9 * i
        c.segment((6.65, y - 0.13), (6.93, y + 0.15), color=ENERGY, width=1.6)
        c.segment((6.65, y + 0.15), (6.93, y - 0.13), color=ENERGY, width=1.6)
        words(c, 7.15, y, s, pos="right")
    words(c, 3.25, 1.1, "An assumption, not a theorem.", color=GREY)

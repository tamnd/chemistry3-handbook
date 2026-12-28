"""T6, Chapter 5, fig:hys-summary-cold-ridge-hot. The chapter in one sketch: two places to stay, a ridge between them, an edge on each side, and which way the tank goes."""

from _t6 import GREY, LINE, MADE, REMOVED, mark, page, plot, says, words
from _t6_05 import BENDS, LIGHTS, branch, feedof, states

from chb.figlib import FULL, figure


@figure("t6-05-summary-cold-ridge-hot", size=(FULL, 3.2), kind="drawing",
        alt="The temperature of the tank against that of the feed. A blue lower branch is called cold, it stays. A red upper branch "
            "is called hot, it stays. A dashed ridge between them joins the two edges. Small blue arrows below the ridge and above "
            "the hot branch point down, small red arrows above the ridge and below the cold branch point up.")
def views(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.2, 1.2, 9.6, 6.9), (262, 322), (250, 455), (), (), "", "")
    [(feedof(BENDS[0] + (BENDS[1] - BENDS[0]) * i / 100), BENDS[0] + (BENDS[1] - BENDS[0]) * i / 100) for i in range(101)]
    branch(c, at, 262.05, BENDS[0], REMOVED, width=3.0)
    branch(c, at, BENDS[0], BENDS[1], LINE, width=1.6, dash="dashed")
    branch(c, at, BENDS[1], states(322)[-1], MADE, width=3.0)
    for f in (266, 280, 287, 294, 301, 318):
        z = [250, *states(f), 455]
        for i, (a, b) in enumerate(zip(z, z[1:])):
            up = i % 2 == 0 if len(z) > 3 or f > 300 else i == 0
            if b - a < 34:
                continue
            m, h = (a + b) / 2, min(14, (b - a) / 2 - 9)
            c.arrow(at(f, m - h if up else m + h), at(f, m + h if up else m - h), color=MADE if up else REMOVED, width=1.5)
    for t in BENDS:
        mark(c, *at(feedof(t), t), "ink", r=0.11)
    words(c, 5.4, 0.8, "temperature of the feed", colour="mutedtext")
    words(c, 0.95, 7.45, "temperature of the tank", pos="right", colour="mutedtext")
    words(c, 9.95, at(0, 441)[1], ["hot: it stays"], pos="right", colour=MADE)
    words(c, 9.95, at(0, 330)[1], ["edge: lights"], pos="right")
    c.segment((9.85, at(0, 330)[1]), at(LIGHTS + 1.2, BENDS[0] + 0.5), color=GREY, width=0.8)
    words(c, 9.95, at(0, 375)[1], ["ridge: it leaves"], pos="right", colour=LINE)
    words(c, 9.95, at(0, 285)[1], ["cold: it stays"], pos="right", colour=REMOVED)
    words(c, at(262, 0)[0] + 0.1, at(0, 397)[1], "goes out", pos="right")
    says(c, 13.2, 0.3, "computed, an invented tank")

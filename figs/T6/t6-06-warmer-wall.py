"""T6, Chapter 6, fig:rwy-warmer-wall. The cube of 10 cm with three temperatures of the wall: two crossings, a touch, none."""

from _t6 import REMOVED, page, root, says, words
from _t6_06 import BAR, SMALL, crossings, fast, heats, hoop, red, same, wavy

from chb.figlib import FULL, figure


@figure("t6-06-warmer-wall", size=(FULL, 3.0), kind="graph",
        alt="One red curve and three parallel blue lines, for walls at 300, 307.8 and 315 kelvins. The left line crosses the curve "
            "twice, the middle one touches it, and the right one stays below it.")
def views(c):
    page(c, FULL, 3.0)
    at = heats(c, (1.5, 1.6, 9.2, 6.2), ts=(295, 340), tt=(300, 310, 320, 330), top=20, yy=(0, 5, 10, 15, 20))
    red(c, at, 295, 335, top=20)
    lim = root(lambda w: 1 if crossings(SMALL, wall=w) else -1, 300, 320)
    same(lim, 307.8, 1)
    for w, dash in ((300, 0.0), (lim, 0.0), (315, 0.0)):
        t = w + 20 / SMALL
        t = min(t, 339)
        wavy(c, at(w, 0), at(t, SMALL * (t - w)), width=1.8)
        p = at(t, SMALL * (t - w))
        words(c, p[0] + (0.0 if w == 300 else 0.28), p[1] + (0.3 if w == 300 else 0), "P" if w == 300 else "Q" if w == lim else "R", colour=REMOVED)
    for t in crossings(SMALL):
        hoop(c, at(t, fast(t)))
    m = root(lambda t: fast(t) * BAR / t ** 2 - SMALL, 300, 340)
    hoop(c, at(m, fast(m)))
    words(c, 9.7, 5.5, ["P: wall at 300 K,", "two crossings"], pos="right", gap=0)
    words(c, 9.7, 4.2, ["Q: wall at 307.8 K,", "it just touches"], pos="right", gap=0)
    words(c, 9.7, 2.9, ["R: wall at 315 K,", "no crossing"], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, the invented cube of 10 cm")

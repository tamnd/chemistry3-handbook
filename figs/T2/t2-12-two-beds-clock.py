"""T2, Chapter 12, fig:mbr-two-beds-clock. The work of two beds minute by minute, with invented round times."""

from _t2 import GREY, MOLECULES, page, says, words
from _t2_01 import rect
from _t2_12 import SALT, bed

from chb.figlib import FULL, figure


@figure("t2-12-two-beds-clock", size=(FULL, 2.2), kind="drawing",
        alt="Two rows of bars over a time from 0 to 12 minutes. Bed A cleans for six minutes, then lets the pressure down for one "
            "minute, gives the gas back for four and fills again for one. Bed B does the same, shifted by six minutes, so that one "
            "of them always cleans.")
def views(c):
    page(c, FULL, 2.2)
    k = lambda t: 2.2 + 0.88 * t
    steps = [("cleans", 6, MOLECULES, 0.45), ("down", 1, GREY, 0.7), ("gives back", 4, SALT, 0.75), ("up", 1, GREY, 0.7)]
    for name, y, shift in (("bed A", 3.6, 0), ("bed B", 2.2, 6)):
        words(c, 1.9, y + 0.4, name, pos="left")
        t = shift
        for what, d, ink, tone in steps + steps:
            a, b = max(t, 0), min(t + d, 12)
            t += d
            if t > 12 + d - 1e-9:
                t -= 0
            lo, hi = (a, b) if b > a else (None, None)
            if lo is None:
                continue
            rect(c, k(lo), y, k(hi), y + 0.8, colour=ink, fill=ink, k=tone)
            words(c, (k(lo) + k(hi)) / 2, y + 0.4, what)
    t = 0
    for what, d, ink, tone in steps[1:]:
        rect(c, k(t), 2.2, k(t + d), 3.0, colour=ink, fill=ink, k=tone)
        words(c, (k(t) + k(t + d)) / 2, 2.6, what)
        t += d
    for t in range(0, 13, 2):
        c.segment((k(t), 1.95), (k(t), 1.85), color="ink", width=0.7)
        words(c, k(t), 1.55, str(t))
    c.segment((k(0), 1.95), (k(12), 1.95), color="ink", width=0.7)
    words(c, k(6), 0.95, "time in minutes")
    words(c, 7.5, 4.95, "at each minute one of the two beds cleans", colour="mutedtext")
    says(c, 13.2, 0.35, "invented times")

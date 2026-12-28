"""T3, Chapter 8, fig:dgr-three-views-a-tail-is-eaten. Seen, drawn, written: a foam that falls, a tail that gets shorter, a curve."""

from _t3 import RIGHT, page, says, words
from _t3_03 import Paper
from _t3_08 import foam, head, jar, left, tail

from chb.figlib import FULL, figure


@figure("t3-08-three-views-a-tail-is-eaten", size=(FULL, 3.2), kind="three-views",
        alt="Three panels. Seen: three jars with less and less foam, on day 0, 5 and 10. Drawn: a tail of twelve carbon atoms, then "
            "eight, then four. Written: a falling curve, one half after 5 days and one quarter after 10 days.")
def views(c):
    page(c, FULL, 3.2)
    for x, t in ((2.2, "seen"), (6.9, "drawn"), (11.3, "written")):
        words(c, x, 7.65, t, colour="mutedtext")
    for x in (4.4, 9.2):
        c.segment((x, 0.5), (x, 7.7), color="light", width=0.8)
    for x, h, d in ((0.95, 2.4, 0), (2.2, 1.2, 5), (3.45, 0.6, 10)):
        jar(c, x, 2.0, 0.95, 4.2, 0.4, lid=False)
        foam(c, x - 0.3, x + 0.3, 3.8, lambda _, h=h: h, seed=3 + d, n=round(55 * h / 2.4), r=(0.07, 0.14))
        words(c, x, 1.5, f"day {d}")
    words(c, 2.2, 0.85, "the foam falls")
    for y, n in ((6.1, 12), (4.4, 8), (2.7, 4)):
        p = head(c, 6.12, y, s=0.26, width=1.1, sign="$^{-}$O$_3$S")
        pts = tail(c, p[0] + 0.24, y, n, step=0.215, rise=0.08, width=1.2)
        c.segment(p, pts[0], width=1.2)
        words(c, 7.6, y - 0.55, f"tail of {n} carbon atoms", colour="mutedtext")
    words(c, 6.9, 0.85, "two atoms at a time")
    f = Paper(c, (10.1, 13.0), (2.2, 6.4), (0, 20), (0, 100))
    f.bottom([0, 5, 10, 20], "days")
    f.left([0, 50, 100], "percent left", grid=True)
    c.path([f.at(0.5 * i, 100 * left(0.5 * i, 5)) for i in range(41)], color=RIGHT, width=1.8)
    words(c, 11.3, 0.85, "one half in 5 days")
    says(c, 13.2, 0.25, "our round numbers")

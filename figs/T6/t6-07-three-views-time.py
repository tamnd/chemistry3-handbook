"""T6, Chapter 7, opening. The time in a vessel, in three views."""

from _t6 import A, REAL, curve, page, panel, plot, under, words
from _t6_07 import FULL, GREY, clock, figure, tanks_e
from _vessels import tank

H = 2.85
TIMES = (0.08, 0.3, 0.2, 0.62, 0.95)


@figure("t6-07-three-views-time", size=(FULL, H), kind="three-views",
        alt="Three views of the time in a vessel. What you see: a tank with a drop of colour that has just fallen in. What the molecules do: five molecules, each with its own clock, which show five different times. What the symbols say: the curve E of t with an area of one.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.1, "What you see")
    tank(c, 2.2, 1.9, w=2.0, h=2.3, reach=0.7, left=0.35, feed=0.0)
    words(c, 2.25, 0.55, ["The colour comes", "out for a long time."])
    panel(c, 4.55, 0.1, 8.95, 7.1, "What the molecules do")
    for k, t in enumerate(TIMES):
        y = 5.75 - 0.9 * k
        c.circle((5.35, y), 0.13, fill=A, color=A)
        c.arrow((5.65, y), (7.2, y), color=GREY, width=1.2)
        clock(c, 7.9, y, 0.38, t)
    words(c, 6.75, 0.55, ["Each one has", "its own time."])
    panel(c, 9.1, 0.1, 13.35, 7.1, "What the symbols say")
    at = plot(c, (9.75, 2.5, 12.6, 4.7), (0, 3.2), (0, 0.8), (), ())
    under(c, at, lambda x: tanks_e(2, x), 0, 3.2, REAL, share=0.75)
    curve(c, at, lambda x: tanks_e(2, x), 0, 3.2, width=2.0)
    words(c, 9.75, 5.35, "$E(t)$", pos="right", colour="mutedtext")
    words(c, 12.6, 2.15, "$t$", colour="mutedtext")
    words(c, 10.55, 3.0, "area 1")
    words(c, 11.2, 0.55, ["One curve holds", "all the times."])


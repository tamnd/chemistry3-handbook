"""T6, Chapter 8, opening. The crowd in three views: a stream, bags with clocks, the sum."""

from _t6 import A, GREY, page, panel, tint, words
from _t6_07 import clock
from _t6_08 import BAG, FULL, figure
from _vessels import tank

H = 2.85


@figure("t6-08-three-views-bags", size=(FULL, H), kind="three-views",
        alt="Three views of the crowd. What you see: a tank with a stream at the outlet. What the molecules do: four closed bags, each with a clock. The longer the time on the clock, the less violet A is in the bag. What the symbols say: the share that is left is the sum of all shares E d t, each multiplied by e to the minus k t.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.1, "What you see")
    tank(c, 2.2, 2.0, w=2.0, h=2.3, reach=0.7, left=0.35)
    words(c, 2.25, 0.75, "A stream comes out.")
    panel(c, 4.55, 0.1, 8.95, 7.1, "What the molecules do")
    for k, t in enumerate((0.1, 0.3, 0.55, 0.9)):
        y = 5.65 - 1.12 * k
        clock(c, 5.75, y, 0.4, t)
        c.circle((7.65, y), 0.47, color=BAG, width=1.8, fill="#ffffff")
        n = (9, 5, 2, 1)[k]
        for i, (a, b) in enumerate(((0, 0), (0.2, 0.12), (-0.2, 0.14), (0.12, -0.22), (-0.16, -0.2), (0.02, 0.27), (0.3, -0.08), (-0.31, -0.04), (-0.02, -0.33))):
            if i < n:
                c.circle((7.65 + a, y + b), 0.07, fill=A, color=A, width=0.5)
            else:
                c.circle((7.65 + a, y + b), 0.07, fill=tint("#B7791F", 0.75), color="#B7791F", width=0.9)
        c.arrow((6.35, y), (7.0, y), color=GREY, width=1.1)
    words(c, 6.75, 0.75, "Each part has its own time.")
    panel(c, 9.1, 0.1, 13.35, 7.1, "What the symbols say")
    words(c, 11.2, 5.35, "$1-X = \\int_0^\\infty E(t)\\,\\mathrm{e}^{-kt}\\,\\mathrm{d}t$")
    c.segment((10.95, 4.8), (10.3, 4.1), color=GREY, width=0.9)
    words(c, 10.2, 3.6, ["how many", "stay so long"], colour="mutedtext")
    c.segment((11.95, 4.8), (12.25, 4.1), color=GREY, width=0.9)
    words(c, 12.3, 3.6, ["how much A", "they keep"], colour="mutedtext")
    words(c, 11.2, 0.75, "The sum is the answer.")

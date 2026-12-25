"""O3, Chapter 9, fig:cuh-check-which-arrow. Two valleys, two passes and four numbered arrows."""

from _o3_09 import GREY, both, hills, level, model, page, say

from chb.figlib import FULL, figure


@figure("o3-09-check-which-arrow-counts", size=(FULL, 2.9), kind="energy-profile",
        alt="An energy curve with two valleys and two passes. Arrow 1 goes from valley A up to pass A. Arrow 2 is the gap between the two "
            "tops. Arrow 3 goes from valley B up to pass B. Arrow 4 is the gap between the two valleys.")
def views(c):
    page(c, FULL, 2.9)
    f = hills(c, (0.9, 0.9, 12.6, 6.6), 0, 14, 42, 88, 70, -34, 96, width=1.9)
    ta, tb, va, vb = f(2, 88), f(8.4, 70), f(4, 0), f(6.4, 14)


    def arrow(n, x, y0, y1, side=1):
        c.arrow((x, y0), (x, y1), color="ink", width=1.3, both=True)
        c.circle((x + 0.42 * side, (y0 + y1) / 2), 0.24, n=48, fill="white", color="ink", width=0.9)
        say(c, x + 0.42 * side, (y0 + y1) / 2, str(n))


    level(c, tuple(ta), (f(6.1, 0)[0], ta[1]))
    level(c, tuple(tb), (f(4.9, 0)[0], tb[1]))
    level(c, (f(2.4, 0)[0], va[1]), (f(5.9, 0)[0], va[1]))
    level(c, (f(5.0, 0)[0], vb[1]), (f(8.2, 0)[0], vb[1]))
    arrow(1, f(2.75, 0)[0], va[1], ta[1], -1)
    arrow(2, f(5.55, 0)[0], tb[1], ta[1])
    arrow(3, f(7.75, 0)[0], vb[1], tb[1])
    arrow(4, f(5.5, 0)[0], va[1], vb[1])
    c.arrow((0.3, 1.0), (0.3, 6.4), color=GREY, width=0.9)
    say(c, 0.3, 6.95, "$G$", pos="right", color="mutedtext")
    model(c, 13.3, 0.25)

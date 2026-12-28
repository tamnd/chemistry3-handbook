"""T6, Chapter 3, fig:sel-toaster-with-a-tail. The spread of the times in one vessel, all with the best mean time, and the B that comes out: a tube, three equal tanks and one tank."""

from _t6 import B, BACK, FILL, GREY, TANK, TUBE, curve, page, plot, rect, says, tint, under, words
from _t6_03 import BEST, ages, hillt, rowb

from chb.figlib import FULL, figure


@figure("t6-03-toaster-with-a-tail", size=(FULL, 3.2), kind="graph",
        alt="Three panels with the time divided by the mean on the axis. In the tube all molecules leave at 1, and 0.774 of B comes "
            "out. In three tanks there is a broad hump, and 0.695 comes out. In one tank the curve is highest at time zero and has "
            "a long tail, and 0.573 comes out. A band marks the times from 0.8 to 1.2.")
def views(c):
    page(c, FULL, 3.2)
    for x0, n, name in zip((0.7, 5.1, 9.5), (0, 3, 1), ("the tube", "three tanks", "one tank")):
        at = plot(c, (x0, 2.9, x0 + 3.4, 6.7), (0, 3), (0, 1.1), (0, 1, 2, 3), (), "", "")
        c.path([at(0.8, 0), at(1.2, 0), at(1.2, 1.1), at(0.8, 1.1)], closed=True, color=None, width=0, fill=tint(B, 0.75), layer=BACK)
        ink = TANK if n else TUBE
        if n:
            under(c, at, lambda u: ages(n, u), 0, 3, ink, share=0.8)
            curve(c, at, lambda u: ages(n, u), 0, 3, colour=ink, width=2.2)
            v = rowb(n, BEST)
        else:
            c.arrow(at(1, 0), at(1, 1.05), color=ink, width=3.0)
            v = hillt(BEST)
        words(c, x0 + 1.7, 7.6, name, colour=ink)
        wide = 3.4
        rect(c, x0, 1.0, x0 + wide, 1.5, colour=GREY, width=0.8)
        rect(c, x0, 1.0, x0 + wide * v, 1.5, colour=B, width=1.2, fill=tint(B, 0.4), layer=FILL)
        words(c, x0 + 1.7, 0.65, f"B: {v:.3f}", colour=B)
    words(c, 6.8, 2.1, "time in the vessel, divided by the mean", colour="mutedtext")
    says(c, 13.2, 0.15, r"computed, $k_2/k_1 = 0.1$, first order")

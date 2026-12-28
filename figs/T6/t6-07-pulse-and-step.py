"""T6, Chapter 7, section 2. The two ways to ask a vessel: a pulse and a step."""

from _t6 import A, REAL, curve, page, panel, plot, words
from _t6_07 import FULL, figure, tanks_e, tanks_f
from _vessels import tank

H = 3.5


@figure("t6-07-pulse-and-step", size=(FULL, H), kind="apparatus",
        alt="Two rows. The pulse: a drop of colour falls into the clear feed at one moment; the feed shows a needle, and the outlet shows a hill with a tail. The step: from one moment on the feed is coloured; the feed shows a stair, and the outlet climbs slowly up to the same height.")
def way(c):
    page(c, FULL, H)
    for k, title in enumerate(("a pulse: all the colour at once", "a step: from now on the feed is coloured")):
        y = 4.55 - 4.4 * k
        panel(c, 0.1, y, 13.35, y + 4.2, title)
        a = plot(c, (0.75, y + 0.85, 3.2, y + 2.55), (0, 3), (0, 1.1), (), ())
        if k == 0:
            c.path([a(0, 0), a(0.5, 0), a(0.5, 1.05), a(0.56, 1.05), a(0.56, 0), a(3, 0)], color=A, width=2.0)
        else:
            c.path([a(0, 0), a(0.5, 0), a(0.5, 0.8), a(3, 0.8)], color=A, width=2.2)
        words(c, 2.0, y + 0.4, "in the feed", colour="mutedtext")
        tank(c, 6.35, y + 0.35, w=1.9, h=2.0, reach=0.85, left=0.45, feed=0.0 if k == 0 else 1.0)
        if k == 0:
            c.circle((4.75, y + 3.25), 0.13, fill=A, color=A)
            c.arrow((4.75, y + 3.1), (4.75, y + 2.75), color=A, width=1.2)
        b = plot(c, (9.6, y + 0.85, 12.7, y + 2.55), (0, 3.6), (0, 1.1), (), ())
        if k == 0:
            curve(c, b, lambda t: 0 if t < 0.5 else 1.15 * tanks_e(2, t - 0.5), 0, 3.6, colour=REAL, width=2.2)
        else:
            curve(c, b, lambda t: 0 if t < 0.5 else 0.8 * tanks_f(2, t - 0.5), 0, 3.6, colour=REAL, width=2.2)
            c.segment(b(0.5, 0.8), b(3.6, 0.8), color=A, width=0.9, dash="dotted")
        words(c, 11.15, y + 0.4, "in the outlet, against the time", colour="mutedtext")

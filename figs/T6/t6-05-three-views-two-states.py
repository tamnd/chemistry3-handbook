"""T6, Chapter 5, fig:hys-three-views-two-states. A tank with two states, in three views."""

import math

from _t6 import GREY, MADE, REMOVED, mol, page, panel, plot, rect, scatter, words
from _t6_05 import COLD, HOT, RIDGE, ess, glass, hoop, line
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-05-three-views-two-states", size=(FULL, 2.95), kind="three-views",
        alt="Three views of a tank with two states. What you see: one tank and two thermometers, one low and one high. What the "
            "molecules do: in the cold tank many violet A and one B, in the hot tank nearly only B, and they move fast. What the "
            "symbols say: a red S and a blue line meet at three points, where heat made equals heat removed.")
def views(c):
    page(c, FULL, 2.95)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    tank(c, 2.3, 2.1, w=1.7, h=1.9, left=0.5, reach=0.7)
    glass(c, 0.75, 1.75, 1.7, 0.12, REMOVED, r=0.1)
    glass(c, 3.95, 3.75, 1.7, 0.95, MADE, r=0.1)
    words(c, 2.3, 5.75, ["today cold,", "or today hot"], colour="mutedtext")
    words(c, 2.25, 0.75, ["One tank, one feed,", "two temperatures."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    for x0, few, ink in ((4.8, 1, REMOVED), (6.85, 7, MADE)):
        rect(c, x0, 1.7, x0 + 1.85, 5.6, colour=ink, width=1.4)
        for k, (x, y) in enumerate(scatter(8, x0 + 0.2, 2.0, x0 + 1.65, 5.3, r=0.17, seed=5)):
            mol(c, x, y, "B" if k < few else "A", r=0.14)
            a = 0.9 + 1.9 * k
            r = 0.3 if few == 1 else 0.48
            c.arrow((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), color=GREY, width=0.8)
    words(c, 5.72, 6.05, "cold: slow", colour=REMOVED)
    words(c, 7.78, 6.05, "hot: fast", colour=MADE)
    words(c, 6.75, 0.75, ["Cold, they keep it cold.", "Hot, they keep it hot."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    at = plot(c, (9.6, 2.5, 12.8, 5.6), (290, 440), (0, 130), (), ())
    ess(c, at, 290, 440, width=2.2)
    line(c, at, 300, high=122, width=1.6)
    for t in (COLD, RIDGE, HOT):
        hoop(c, at(t, t - 300), r=0.12)
    words(c, 11.2, 2.15, "temperature", colour="mutedtext")
    words(c, 9.6, 6.25, "heat", pos="right", colour="mutedtext")
    words(c, 11.2, 1.55, r"$X\,\Delta T_\mathrm{ad} = T - T_0$")
    words(c, 11.2, 0.75, ["Heat made is heat", "removed, three times."])

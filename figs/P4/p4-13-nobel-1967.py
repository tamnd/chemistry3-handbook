"""P4, Chapter 13, fig:jum-nobel-1967. Three names and what they made visible."""

from _p4_13 import FULL, HIDDEN, LIGHT, PUSH, USED, bulb, card, frame, lines, math, page, way

from chb.figlib import figure


@figure("p4-13-nobel-1967", size=(FULL, 2.3), kind="drawing",
        alt="Two cards. The left one has the name Manfred Eigen, a curve that goes back to rest after a push, and the words: reactions of ions in millionths of a second. The right one has the names Ronald "
            "Norrish and George Porter, two lamps, and the words: free radicals and their spectra, just after a flash.")
def prize(c):
    page(c, FULL, 2.3)
    card(c, 0.05, 0.1, 6.55, 5.7)
    card(c, 6.9, 0.1, 13.4, 5.7)
    c.text((3.3, 5.2), "Manfred Eigen", pos="center", color=PUSH)
    c.text((10.15, 5.2), "Ronald Norrish and George Porter", pos="center", color=PUSH)
    f = frame(c, (-1, 5), (0, 1), (1.3, 2.0, 5.3, 4.4))
    f.axes("t", "", "", "", xticks=(), yticks=(), over=0.25)
    f.curve(lambda t: 0.15 if t < 0 else 0.15 + 0.7 * math.exp(-t), 0.001, 5, color=USED, width=2.2)
    f.curve(lambda t: 0.15, -1, 0, color=USED, width=2.2)
    way(c, tuple(f(0, 0.17)), tuple(f(0, 0.85)), color=PUSH, width=1.8)
    lines(c, 3.3, 1.35, "ions that meet, followed over", "millionths of a second")
    bulb(c, 8.4, 3.4, 0.42, PUSH)
    bulb(c, 11.6, 3.4, 0.3, LIGHT)
    way(c, (9.3, 3.4), (10.9, 3.4), width=1.2)
    c.text((10.1, 3.75), "later", pos="center")
    lines(c, 10.15, 1.35, "free radicals and their spectra,", "just after a flash")

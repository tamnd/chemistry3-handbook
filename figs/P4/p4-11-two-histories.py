"""P4, Chapter 11, fig:hel-two-histories. The stories of 1913, 1914 and 1925, and the one curve that all three give."""

from _p4_11 import BACK, FORWARD, FULL, card, frame, full, page, way

from chb.figlib import figure

STORIES = (("1913", "S comes and goes in balance", (1.7, 1.7, 0.7), "\\frac{k_{-1}}{k_1}"),
           ("1914", "S comes in and never leaves", (1.7, 0, 1.7), "\\frac{k_2}{k_1}"),
           ("1925", "neither is assumed", (1.7, 1.7, 1.7), "\\frac{k_{-1}+k_2}{k_1}"))


@figure("p4-11-two-histories", size=(FULL, 2.85), kind="story",
        alt="Three cards. 1913: arrows from E and S to ES and back, and a thin arrow to P; the constant is k minus 1 over k 1. 1914: no arrow back; "
            "the constant is k 2 over k 1. 1925: all three arrows; the constant is the sum over k 1. Under each card is the same curve.")
def stories(c):
    page(c, FULL, 2.85)
    for i, (year, words, (on, off, turn), k) in enumerate(STORIES):
        x, y = 0.08 + 4.5 * i, 5.25
        card(c, x, 0.08, x + 4.3, 7.1)
        c.text((x + 2.15, 6.7), year, pos="center")
        c.text((x + 2.15, 6.2), words, pos="center", color="muted", size="footnotesize")
        c.label((x + 0.68, y), "\\mathrm{E+S}", pos="center")
        c.label((x + 2.55, y), "\\mathrm{ES}", pos="center")
        c.label((x + 3.98, y), "\\mathrm{P}", pos="center")
        way(c, (x + 1.3, y + 0.13), (x + 2.15, y + 0.13), color=FORWARD, width=on)
        if off:
            way(c, (x + 2.15, y - 0.13), (x + 1.3, y - 0.13), color=BACK, width=off)
        way(c, (x + 2.95, y), (x + 3.75, y), color=FORWARD, width=turn)
        c.text((x + 0.2, 3.95), "the constant:", pos="right", gap=0, color="muted")
        c.label((x + 3.2, 3.95), k, pos="center")
        f = frame(c, (0, 6), (0, 1), (x + 0.6, 0.75, x + 3.2, 2.7))
        f.axes("[\\mathrm{S}]", "r_0", "", "", xticks=(), yticks=(), over=0.2)
        f.curve(full, 0, 6, color=FORWARD)

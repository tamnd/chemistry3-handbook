"""Q2, Chapter 10, fig:irn-cloud-turns. A closed cloud in a strong magnet: the round of the electrons and the field that they make."""

from _q2_10 import EXACT, FULL, GREY, HYBRID, arrow, page, pi, rect, tint, words

from chb.figlib import figure


from math import cos, sin

@figure("q2-10-cloud-turns-in-a-field", size=(FULL, 2.7), kind="drawing",
        alt="Left: grey arrows for the field of the magnet, all pointing up. In the middle a round blue cloud with a nucleus and a ring with arrow heads for "
            "the round of the electrons. A red arrow at the nucleus points down. Right: the lengths beside each other, a long grey arrow up, a short red "
            "one down, and what is left for the nucleus.")
def fig(c):
    page(c, FULL, 2.7)
    for x in (0.7, 1.5, 6.5, 7.3):
        arrow(c, (x, 0.7), (x, 5.9), color=GREY, width=1.4)
    mid = (4.0, 3.3)
    for r, k in ((2.0, 0.9), (1.5, 0.8), (1.0, 0.66), (0.55, 0.5)):
        c.path([(mid[0] + r * cos(t * pi / 30), mid[1] + r * sin(t * pi / 30)) for t in range(60)], closed=True, color=None, fill=tint(HYBRID, k))
    # the charge is negative, so the electrons go against the current that weakens the field: to the right in front
    ring = [(mid[0] + 1.65 * cos(t * pi / 40), mid[1] + 0.5 * sin(t * pi / 40)) for t in range(81)]
    c.path(ring, color=HYBRID, width=1.6)
    for a in (22, 62):
        arrow(c, ring[a], ring[a + 2], color=HYBRID, width=1.6)
    arrow(c, (mid[0], mid[1] + 0.1), (mid[0], mid[1] - 1.5), color=EXACT, width=2.0)
    c.path([(mid[0] + 0.13 * cos(t * pi / 10), mid[1] + 0.13 * sin(t * pi / 10)) for t in range(20)], closed=True, color=None, fill="#000000")
    words(c, 1.1, 6.35, "the magnet", color=GREY)
    words(c, 4.0, 5.75, "electrons go round", color=HYBRID)
    c.segment((8.3, 0.4), (8.3, 6.4), color=GREY, width=0.5)
    words(c, 11.0, 6.35, "at the nucleus")
    for x, a, b, hue, s in ((9.2, 0.9, 5.4, GREY, "magnet"), (10.9, 5.4, 4.7, EXACT, "electrons"), (12.6, 0.9, 4.7, "#000000", "left over")):
        arrow(c, (x, a), (x, b), color=hue, width=2.0)
        words(c, x, 0.4, s, color=hue)
    c.segment((9.2, 5.4), (10.9, 5.4), color=GREY, width=0.5, dash="dashed")
    c.segment((10.9, 4.7), (12.6, 4.7), color=GREY, width=0.5, dash="dashed")

"""O1, Chapter 13, fig:oxy-breath. Two breath tests: the old one with a colour and a light meter, and a fuel cell."""

from _o1_13 import IN, OUT, arrow, ball, lines, page, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

COLOURS = "real"
H = 2.75
ORANGE, GREEN = "#E9761A", "#4F8F5B"


def vessel(c, x, y, colour):
    c.rounded_rect(x - 0.42, y, x + 0.42, y + 1.5, 0.12, fill=colour, color=None, layer=FILL)
    c.path([(x - 0.42, y + 1.95), (x - 0.42, y + 0.1), (x - 0.32, y), (x + 0.32, y), (x + 0.42, y + 0.1), (x + 0.42, y + 1.95)], color="ink", width=1.0)


@figure("o1-13-breath-colour", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Left, then: breath goes through a tube into a small glass with an orange solution between a lamp and a light meter. With ethanol the orange solution turns green. Right, "
            "now: a fuel cell. Breath with ethanol comes to the left electrode, electrons go through a wire and a meter to the right electrode, and there the oxygen of the air takes them.")
def breath(c):
    page(c, FULL, H)
    c.segment((5.85, 0.3), (5.85, 6.7), color="light", width=0.8)
    words(c, 3.2, 6.55, "then", "accent")
    words(c, 10.2, 6.55, "now", "accent")
    # the old instrument
    vessel(c, 2.6, 2.6, ORANGE)
    c.path([(2.5, 5.65), (2.5, 2.95)], color="ink", width=2.6)
    c.path([(2.5, 5.65), (2.5, 2.97)], color="white", width=1.3)
    arrow(c, (1.0, 5.6), (2.3, 5.6), "mutedtext")
    words(c, 0.9, 5.95, "breath", "mutedtext", "right")
    for bx, by in ((2.72, 3.15), (2.6, 3.45), (2.78, 3.75)):
        c.circle((bx, by), 0.06, color="white", width=0.7)
    ball(c, (0.85, 3.35), 0.34, "#FDE68A", "", edge="ink")
    words(c, 0.85, 2.7, "lamp")
    for s in (0, 0.18, -0.18):
        c.segment((1.28, 3.35 + s), (2.05, 3.35 + s), color=ORANGE, width=0.9)
    c.segment((3.1, 3.35), (3.75, 3.35), color=ORANGE, width=0.9)
    c.rounded_rect(3.8, 2.85, 5.0, 3.85, 0.1, fill="#F6F6F4", color="ink", width=0.9)
    c.arc((4.4, 3.05), 0.45, 25, 155, color="ink", width=0.8)
    c.segment((4.4, 3.05), (4.64, 3.42), color=OUT, width=1.2)
    words(c, 4.4, 2.5, "light meter")
    c.rounded_rect(1.0, 0.9, 1.7, 1.4, 0.08, fill=ORANGE, color="ink", width=0.7)
    c.rounded_rect(4.1, 0.9, 4.8, 1.4, 0.08, fill=GREEN, color="ink", width=0.7)
    arrow(c, (1.95, 1.15), (3.85, 1.15))
    words(c, 2.9, 1.45, "3 electrons")
    words(c, 1.35, 0.5, "$\\mathrm{Cr}$, $+6$")
    words(c, 4.45, 0.5, "$\\mathrm{Cr}$, $+3$")
    # the fuel cell
    y0, y1 = 1.3, 3.9
    c.rounded_rect(9.65, y0, 10.75, y1, 0.06, fill="#DCE7F3", color="ink", width=0.8)
    for x in (9.4, 10.75):
        c.rounded_rect(x, y0, x + 0.25, y1, 0.04, fill="#4B5563", color="ink", width=0.6)
    c.path([(9.52, y1), (9.52, 5.2), (9.75, 5.2)], color="ink", width=1.3)
    c.path([(10.65, 5.2), (10.88, 5.2), (10.88, y1)], color="ink", width=1.3)
    c.circle((10.2, 5.2), 0.45, fill="white", color="ink", width=1.0)
    c.segment((10.2, 5.0), (10.42, 5.42), color=OUT, width=1.3)
    arrow(c, (9.25, 4.3), (9.25, 5.1), IN)
    words(c, 9.15, 4.7, "electrons", IN, "left")
    arrow(c, (11.15, 5.1), (11.15, 4.3), IN)
    arrow(c, (9.8, 2.6), (10.6, 2.6), OUT)
    words(c, 10.2, 2.95, "H$^+$", OUT)
    arrow(c, (8.35, 3.4), (9.25, 3.4))
    lines(c, 8.25, 3.4, ["breath with", "ethanol"], pos="left")
    arrow(c, (9.25, 1.8), (8.35, 1.8))
    lines(c, 8.25, 1.8, ["a higher", "rung"], pos="left")
    arrow(c, (11.95, 3.4), (11.1, 3.4))
    lines(c, 12.05, 3.4, ["oxygen", "of the air"], pos="right")
    arrow(c, (11.1, 1.8), (11.95, 1.8))
    words(c, 12.05, 1.8, "water", pos="right")
    words(c, 10.2, 0.65, "a fuel cell")

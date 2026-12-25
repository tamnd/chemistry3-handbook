"""P5, Chapter 3, fig:rgd-machine. The parts of a machine that hears one line, as an idea."""

from _p5_03 import FULL, GREY, JUMP, SHAKE, TURN, figure, math, page, say, says

H = 2.3


@figure("p5-03-machine-for-one-line", size=(FULL, H), kind="apparatus",
        alt="From left to right: a box with the word source, a wavy arrow, a long closed tube with a plate inside, a second wavy arrow and a box with the word receiver. Above the tube a box switches the field on and off, and a dashed line leads from it to the receiver.")
def draw(c):
    page(c, FULL, H)
    y = 2.0
    c.rounded_rect(0.2, y - 0.5, 2.2, y + 0.5, 0.12, color=TURN, width=1.3)
    say(c, 1.2, y, "source", pos="center", size="normalsize")
    c.rounded_rect(11.2, y - 0.5, 13.2, y + 0.5, 0.12, color=TURN, width=1.3)
    say(c, 12.2, y, "receiver", pos="center", size="normalsize")
    c.rounded_rect(3.5, y - 0.55, 9.9, y + 0.55, 0.2, color="ink", width=1.4)
    c.segment((3.9, y), (9.5, y), color=GREY, width=2.6)
    say(c, 6.7, y - 0.28, "plate", pos="center", color="mutedtext", size="footnotesize")
    say(c, 6.7, y - 0.95, "long closed tube with a little gas", pos="center")
    for a, b in ((2.3, 3.35), (10.0, 11.05)):
        c.path([(a + (b - a - 0.2) * t / 40, y + 0.13 * math.sin(math.tau * 2.5 * t / 40)) for t in range(41)], color=JUMP, width=1.3)
        c.arrow((b - 0.2, y), (b, y), color=JUMP, width=1.3)
    c.rounded_rect(4.9, 4.2, 8.5, 5.2, 0.12, color=SHAKE, width=1.3)
    say(c, 6.7, 4.92, "field: on, off, on, off", pos="center")
    base, step = 4.35, 0.4
    pts, x = [], 5.4
    for k in range(7):
        lvl = base + (0.25 if k % 2 else 0)
        pts += [(x, lvl), (x + step - 0.03, lvl)]
        x += step - 0.03
    c.path(pts, color=SHAKE, width=1.1)
    c.segment((6.7, 4.2), (6.7, y + 0.02), color=SHAKE, width=1.3)
    c.path([(8.5, 4.7), (12.2, 4.7), (12.2, 2.75)], color=SHAKE, width=1.1, dash="dashed")
    c.arrow((12.2, 2.9), (12.2, 2.55), color=SHAKE, width=1.1)
    say(c, 8.7, 5.0, "listens only in this beat", color=SHAKE)
    says(c, 0.2, 0.25, "drawn, not to scale", pos="right")

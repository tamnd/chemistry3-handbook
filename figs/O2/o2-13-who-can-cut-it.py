"""O2, Chapter 13, fig:sug-who-cuts. Who has which key: a person, a cow, and the guests in the stomach of the cow."""

import numpy as np
from _o2_13 import ALPHA, BETA, GREY, key, oval, page, panel, say, tint

from chb.figlib import FULL, figure

H = 2.9


def person(c, x, y):
    c.circle((x, y + 2.85), 0.42, color=GREY, width=1.3, fill="white")
    c.polygon([(x - 0.75, y + 2.3), (x + 0.75, y + 2.3), (x + 0.62, y + 0.0), (x - 0.62, y + 0.0)], color=GREY, width=1.3, fill=tint(GREY, 0.9))
    for s in (-1, 1):
        c.segment((x + 0.75 * s, y + 2.2), (x + 1.15 * s, y + 0.75), color=GREY, width=2.4)
    oval(c, (x, y + 1.0), 0.4, 0.5, ALPHA, fill="white")


def cow(c, x, y):
    c.rounded_rect(x - 1.75, y + 0.9, x + 1.35, y + 2.6, 0.55, color=GREY, width=1.3, fill="white")
    for dx in (-1.35, -0.95, 0.6, 1.0):
        c.segment((x + dx, y + 0.95), (x + dx, y - 0.05), color=GREY, width=2.6)
    oval(c, (x + 1.85, y + 2.5), 0.62, 0.36, turn=-25, fill="white", width=1.3)
    c.path([(x + 1.35, y + 2.75), (x + 1.2, y + 3.15), (x + 1.45, y + 2.88)], color=GREY, width=1.3)
    c.circle((x + 1.75, y + 2.62), 0.05, color="ink", width=0.4, fill="ink")
    c.path([(x - 1.72, y + 2.1), (x - 2.0, y + 1.7), (x - 1.95, y + 0.9)], color=GREY, width=1.6)
    oval(c, (x - 1.2, y + 2.15), 0.34, 0.2, fill=tint(GREY, 0.6), width=0.6)
    oval(c, (x + 0.75, y + 2.3), 0.28, 0.16, fill=tint(GREY, 0.6), width=0.6)
    oval(c, (x - 0.25, y + 1.65), 0.8, 0.55, BETA, fill=tint(BETA, 0.88))
    for dx, dy, turn in ((-0.45, 0.2, 20), (0.0, -0.2, -30), (0.35, 0.15, 60), (-0.35, -0.25, 80), (0.05, 0.28, 0)):
        p, u = np.array([x - 0.25 + dx, y + 1.65 + dy]), np.radians(turn)
        d = 0.1 * np.array([np.cos(u), np.sin(u)])
        c.segment(p - d, p + d, color=BETA, width=3.2)


@figure("o2-13-who-can-cut-it", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, a person with a brown key for the α bond: bread is food, and the wall of a plant goes through. Right, a cow with the same brown key. In her first stomach there are small blue rods, the bacteria, and they hold a blue key for the β bond.")
def who(c):
    page(c, FULL, H)
    panel(c, 0.05, 0.05, 5.6, 7.25)
    panel(c, 5.75, 0.05, 13.41, 7.25)
    person(c, 1.6, 3.0)
    key(c, 3.2, 5.3, "α", ALPHA)
    say(c, 3.05, 4.45, "for starch", ALPHA, "right")
    say(c, 0.4, 2.15, "starch: food", pos="right")
    say(c, 0.4, 1.6, "cellulose: it goes through", pos="right")
    say(c, 0.4, 0.55, "a person", GREY, "right")
    cow(c, 8.0, 3.0)
    key(c, 10.95, 6.3, "α", ALPHA)
    say(c, 10.65, 5.5, "her own key", ALPHA, "right")
    key(c, 10.95, 4.35, "β", BETA)
    say(c, 10.4, 3.65, "the key of the guests", BETA, "right")
    c.segment((8.45, 4.55), (10.6, 4.38), color=BETA, width=0.9, dash="dotted")
    say(c, 6.1, 2.15, "blue: bacteria in her first stomach", BETA, "right")
    say(c, 6.1, 1.6, "with them, grass is food", pos="right")
    say(c, 6.1, 0.55, "a cow", GREY, "right")

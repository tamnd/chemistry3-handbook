"""O2, Chapter 10, fig:dir-three-views. Bromine and benzene: the colour in the flask, the two molecules, and the equation."""

import math

import numpy as np
from _o2 import page
from _o2_10 import GREY, IN, Ring, arrow, group, say, tint

from chb.figlib import FULL, elements, figure

H = 2.6
ORANGE = "#EA7A1A"


def flask(c, x, y, colour, words, mist=False):
    r = 0.78
    a = np.radians(np.linspace(105, 435, 60))
    ball = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
    low = [p for p in ball if p[1] < y + 0.12]
    c.path(low, color=None, fill=colour, closed=True)
    c.path([(x - 0.2, y + 1.55), ball[0], *ball[1:-1], ball[-1], (x + 0.2, y + 1.55)], color=GREY, width=1.1)
    if mist:
        for k, (dx, dy, s) in enumerate(((0.0, 1.85, 0.17), (0.25, 2.05, 0.14), (-0.22, 2.12, 0.13), (0.05, 2.3, 0.12))):
            c.circle((x + dx, y + dy), s, color=GREY, width=0.5, fill=tint(GREY, 0.85))
    for k, w in enumerate(words):
        say(c, x, y - 1.15 - 0.42 * k, w)


def ball(c, p, symbol, r):
    ink = elements.colour(symbol)
    c.circle(p, r, color="ink", width=0.6, fill=ink)


@figure("o2-10-three-views-bromine-and-ring", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. What you see: two round flasks, the first with an orange liquid and no helper, the second with a pale liquid, a helper and a white mist over its neck. "
            "What the molecules do: a ring of six carbon atoms and six hydrogen atoms, and beside it two bromine atoms joined to each other. "
            "What we write: the ring and Br2 give the ring with Br and HBr, with FeBr3 over the arrow.")
def views(c):
    page(c, FULL, H)
    for k, words in enumerate(("What you see", "What the molecules do", "What we write")):
        x = 0.05 + 4.5 * k
        c.rounded_rect(x, 0.65, x + 4.35, 6.5, 0.15, color="light", width=0.8, fill="white")
        say(c, x + 2.17, 0.3, words)
    flask(c, 1.15, 3.15, tint(ORANGE, 0.25), ("no helper:", "still orange"))
    flask(c, 3.3, 3.15, tint(ORANGE, 0.88), ("with helper:", "pale"), mist=True)
    o, b = np.array([6.35, 3.3]), 0.72
    u = [np.array([math.cos(math.radians(90 - 60 * k)), math.sin(math.radians(90 - 60 * k))]) for k in range(6)]
    for k in range(6):
        c.segment(o + b * u[k], o + b * u[(k + 1) % 6], color=GREY, width=3.0)
        c.segment(o + b * u[k], o + 1.42 * b * u[k], color=GREY, width=3.0)
    for k in range(6):
        ball(c, o + b * u[k], "C", 0.23)
        ball(c, o + 1.5 * b * u[k], "H", 0.16)
    p, q = np.array([7.75, 4.75]), np.array([8.42, 5.3])
    c.segment(p, q, color=GREY, width=3.0)
    ball(c, p, "Br", 0.31)
    ball(c, q, "Br", 0.31)
    say(c, 6.65, 1.2, "bromine comes to the ring")
    a = Ring(c, 10.15, 5.05, 0.6)
    group(c, (11.35, 5.05), "+")
    group(c, (11.85, 5.05), "Br2", colour=None)
    arrow(c, (11.2, 4.05), (11.2, 2.95))
    c.label((11.35, 3.5), r"\mathrm{FeBr_3}", pos="right", gap=0)
    r = Ring(c, 10.15, 1.65, 0.6)
    r.guest(1, "Br", IN)
    group(c, (11.35, 1.65), "+")
    group(c, (11.85, 1.65), "HBr")

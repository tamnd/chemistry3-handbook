"""O1, Chapter 9, fig:eli-opening. Two pages of a notebook: the plan of an ether, and the tube with a full balloon."""

import math

import numpy as np
from _o1 import bent
from _o1_09 import IN, OUT, arrow, mark, page, put_sk, tint, way, words

from chb.figlib import FULL, figure


def balloon(c, x, y, k=1.0, colour="#E9A23B"):
    """A full balloon with its mouth at (x, y)."""
    pts = [(x + k * 1.05 * math.sin(t) * (1 - 0.18 * math.cos(t)), y + k * (1.5 - 1.25 * math.cos(t))) for t in np.linspace(0.12, 2 * math.pi - 0.12, 80)]
    c.path(pts, closed=True, fill=tint(colour, 0.55), color="ink", width=1.1)
    c.path([(x - 0.55 * k, y + 1.9 * k), (x - 0.6 * k, y + 2.15 * k), (x - 0.42 * k, y + 2.4 * k)], color="white", width=2.2)


@figure("o1-09-opening-notebook", size=(FULL, 2.75), kind="drawing",
        alt="An open notebook. The left page has the words: the plan. Ethoxide, marked comes in, meets 2-bromo-2-methylpropane, whose bromine is "
            "marked goes out, with two curved arrows, and an arrow leads down to the ether. The right page has the words: next morning. A tube with "
            "a little liquid carries a full balloon. Beside it stand the notes: bromide, yes; ether, hardly any; gas, C4H8.")
def opening(c):
    page(c, FULL, 2.75)
    paper = "#FBF7EC"
    for x0, x1 in ((0.25, 6.65), (6.8, 13.2)):
        c.rounded_rect(x0, 0.2, x1, 6.75, 0.12, fill=paper, color="ink", width=1.0)
        for y in np.arange(0.95, 6.0, 0.62):
            c.segment((x0 + 0.15, y), (x1 - 0.15, y), color=tint("#7AA2D6", 0.72), width=0.5)
    for y in np.arange(0.7, 6.6, 0.62):
        c.circle((6.5, y), 0.06, fill="white", color="ink", width=0.6)
        c.circle((6.95, y), 0.06, fill="white", color="ink", width=0.6)
        c.segment((6.5, y), (6.95, y), color="muted", width=1.4)
    words(c, 0.55, 6.3, "The plan: an ether", "ink", "right")
    d, at = put_sk(c, "ethoxide", 0.6, 4.6)
    mark(c, at(3), IN, 0.3)
    e, to = put_sk(c, "2-bromo-2-methylpropane", 3.5, 4.35)
    mark(c, to(5), OUT, 0.34)
    bent(c, at(3) + [0.28, 0.05], to(2) + [-0.12, 0.08], 0.35, IN)
    mid = (to(2) + to(5)) / 2
    bent(c, mid + [0.12, 0.05], to(5) + [0.3, 0.1], -0.3, OUT)
    words(c, at(3)[0], 3.75, "comes in", IN)
    words(c, 4.6, 5.65, "goes out", OUT)
    arrow(c, (3.2, 3.4), (3.2, 2.6))
    put_sk(c, "2-ethoxy-2-methylpropane", 1.9, 1.6)
    words(c, 7.35, 6.3, "Next morning", "ink", "right")
    x, y = 8.6, 0.55
    c.path([(x - 0.42, y + 0.42)] + [(x + 0.42 * math.cos(t), y + 0.42 + 0.42 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 30)] + [(x + 0.42, y + 1.5), (x - 0.42, y + 1.5)],
           closed=True, fill=tint("#E9C46A", 0.7), color=None)
    c.path([(x - 0.45, y + 3.0), (x - 0.45, y + 0.45)] + [(x + 0.45 * math.cos(t), y + 0.45 + 0.45 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 30)] + [(x + 0.45, y + 3.0)],
           color="ink", width=1.2)
    c.polygon([(x - 0.5, y + 2.85), (x + 0.5, y + 2.85), (x + 0.16, y + 3.35), (x - 0.16, y + 3.35)], fill=tint("#E9A23B", 0.4), color="ink", width=1.0)
    balloon(c, x, y + 3.05, 0.72)
    for k, (a, b, colour) in enumerate((("bromide:", "yes", "ink"), ("ether:", "hardly any", "ink"), ("gas:", r"$\mathrm{C_4H_8}$", OUT))):
        words(c, 10.15, 4.6 - 0.93 * k, a, "mutedtext", "right")
        words(c, 11.55, 4.6 - 0.93 * k, b, colour, "right")

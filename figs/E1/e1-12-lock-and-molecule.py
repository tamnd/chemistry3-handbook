"""E1, Chapter 12, fig:pil-lock-and-molecule. An enzyme with a tunnel, open and with a piece of aspirin fixed in it."""

import math

from _e1 import page
from _e1_12 import ACTIVE, rod, tint, words

from chb.figlib import FULL, figure

PROTEIN = "#8FA9BD"
RAW = "#8A6100"


def protein(c, x, y):
    """A lump of protein with a tunnel from below: the outline has fixed waves."""
    out = []
    for t in range(-62, 243, 4):
        a = math.radians(t)
        r = 1.0 + 0.045 * math.sin(5 * a) + 0.035 * math.cos(9 * a)
        out.append((x + 2.15 * r * math.cos(a), y + 1.85 * r * math.sin(a)))
    tunnel = [(x - 0.42, y - 1.65), (x - 0.42, y - 0.2), (x - 0.62, y + 0.1), (x - 0.6, y + 0.65), (x - 0.2, y + 0.95), (x + 0.3, y + 0.9), (x + 0.62, y + 0.55),
              (x + 0.6, y + 0.05), (x + 0.42, y - 0.2), (x + 0.42, y - 1.65)]
    c.path([*out, *tunnel], closed=True, color="ink", width=1.0, fill=tint(PROTEIN, 0.35))


def raw(c, p, turn=90):
    c.path(rod(p, turn, 0.62, 0.17), closed=True, color="ink", width=0.7, fill=tint(RAW, 0.35))


def messenger(c, p):
    c.path([(p[0] + 0.24 * math.cos(math.radians(a)), p[1] + 0.24 * math.sin(math.radians(a))) for a in range(90, 450, 72)], closed=True, color="ink", width=0.7,
           fill=tint("#5B3E8C", 0.4))


@figure("e1-12-lock-and-molecule", size=(FULL, 2.65), kind="mechanism",
        alt="Two pictures of a large protein with a tunnel from below. Left: brown rods, the raw material, go into the tunnel, and violet five-sided shapes, the messenger, come out. "
            "Right: a dark red piece sits fixed in the tunnel, the brown rods stay outside, and no messenger comes out. The rest of the aspirin molecule floats away.")
def lock(c):
    page(c, FULL, 2.65)
    for k, x in enumerate((3.2, 10.1)):
        y = 4.35
        protein(c, x, y)
        words(c, x, 0.3, ("open: messengers are made", "blocked: nearly none are made")[k])
        if k == 0:
            raw(c, (x - 0.02, y - 1.35))
            raw(c, (x + 0.15, y + 0.05), 105)
            raw(c, (x - 0.35, 1.05), 110)
            c.arrow((x - 1.35, 1.35), (x - 0.75, 2.0), color=RAW, width=1.2)
            words(c, x - 1.0, 0.98, "raw material", pos="left")
            for q in ((x + 1.35, 1.7), (x + 2.1, 1.25), (x + 2.9, 1.85)):
                messenger(c, q)
            c.arrow((x + 0.55, 2.0), (x + 1.05, 1.8), color="#5B3E8C", width=1.2)
            words(c, x + 1.5, 0.85, "messenger", pos="right")
        else:
            c.circle((x + 0.05, y - 0.55), 0.32, color="ink", width=0.8, fill=ACTIVE)
            c.segment((x + 0.38, y - 0.55), (x + 0.6, y - 0.55), color="ink", width=2.0)
            c.segment((x + 0.05, y - 0.55), (x - 2.55, y - 1.7), color="ink", width=0.6)
            words(c, x - 2.3, y - 2.05, "a piece of aspirin,", pos="center")
            words(c, x - 2.3, y - 2.47, "fixed", pos="center")
            for q, t in (((x - 0.45, 1.0), 95), ((x + 0.1, 1.05), 80), ((x + 0.02, 1.98), 90)):
                raw(c, q, t)
            c.path([(x + 1.75 + 0.3 * math.cos(math.radians(a)), 1.5 + 0.3 * math.sin(math.radians(a))) for a in range(30, 390, 60)], closed=True, color=ACTIVE, width=1.4)
            c.segment((x + 2.01, 1.65), (x + 2.3, 1.82), color=ACTIVE, width=1.4)
            c.segment((x + 1.75, 1.8), (x + 1.75, 2.1), color=ACTIVE, width=1.4)
            words(c, x + 1.85, 0.85, "the rest leaves")

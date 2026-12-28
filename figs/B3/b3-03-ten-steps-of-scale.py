"""B3, Chapter 3, fig:pkg-ten-steps. Ten pieces of packed DNA from one pair to the X of a dividing cell."""

import math

import numpy as np
from _b3 import DNA, EDGE, PROTEIN, page, tint
from _b3_01 import helix, panel, words
from _b3_03 import bead, heap, loop
from chb.figlib import FULL, figure

KNOWN, SEEN = "#0F6868", "#A16207"
INKS = ("#1E3A8A", "#B45309", "#0F6868", "#86198F", "#4D7C0F", "#BE123C", "#0E7490", "#7C3AED")


def pair(c, x, y):
    c.polygon([(x - 0.75, y - 0.17), (x + 0.12, y - 0.17), (x + 0.12, y + 0.17), (x - 0.75, y + 0.17)], fill=tint(DNA, 0.45), color=DNA, width=1.0)
    c.polygon([(x + 0.2, y - 0.17), (x + 0.75, y - 0.17), (x + 0.75, y + 0.17), (x + 0.2, y + 0.17)], fill=tint(DNA, 0.8), color=DNA, width=1.0)
    for s in (1, -1):
        c.circle((x + 0.95 * s, y), 0.17, fill="white", color=EDGE, width=0.9)
        c.segment((x + 0.95 * s - 0.08, y), (x + 0.95 * s + 0.08, y), color=EDGE, width=0.9)


def dots(c, pts, step, r):
    """Beads along a thread, one for each `step` of its length."""
    gone, last, k = 0.0, pts[0], 0
    for p in pts[1:]:
        gone += math.dist(p, last)
        last = p
        if gone >= step * (k + 0.5):
            k += 1
            c.circle(p, r, fill=tint(PROTEIN, 0.6), color=PROTEIN, width=0.6)
    return k


def string(c, x, y):
    pts = [(x - 1.05 + 2.1 * k / 50, y + 0.3 * math.sin(2.2 * math.pi * k / 50)) for k in range(51)]
    c.path(pts, color=DNA, width=1.2)
    dots(c, pts, sum(math.dist(a, b) for a, b in zip(pts, pts[1:], strict=False)) / 5, 0.17)


def fifty(c, x, y):
    pts = heap((x, y), 0.8, 175, 0.085, 11, stiff=0.3)
    c.path(pts, color=DNA, width=0.7)
    dots(c, pts, 0.085 * 174 / 50, 0.095)


def one_loop(c, x, y):
    pts = [(x - 1.05, y - 0.72), (x - 0.4, y - 0.7), (x - 0.12, y - 0.62), *loop(x, y - 0.66, 0.68, foot=10)[::-1], (x + 0.12, y - 0.62), (x + 0.4, y - 0.7), (x + 1.05, y - 0.72)]
    c.path(pts, color=DNA, width=1.5)
    c.path([(x + 0.24 * math.cos(t), y - 0.6 + 0.08 * math.sin(t)) for t in np.linspace(0, 6.3, 24)], color="#C2410C", width=1.8)


def ten_loops(c, x, y):
    for k in range(10):
        a = math.radians(36 * k)
        c.path(loop(x + 0.2 * math.cos(a), y + 0.2 * math.sin(a), 0.33, 36 * k, foot=16), color=DNA, width=1.1, closed=True)
    c.circle((x, y), 0.17, fill="#C2410C", color=None)


def territory(c, x, y):
    for k, (dx, dy) in enumerate(((-0.35, 0.1), (0.3, 0.2), (0.0, -0.3))):
        c.path(heap((x + dx, y + dy), 0.52, 230, 0.07, 30 + k, stiff=0.25), color=tint(DNA, 0.12 * k) if k else DNA, width=0.7)


def nucleus(c, x, y):
    c.circle((x, y), 0.92, fill="#F6F8FB", color=EDGE, width=1.3)
    rng = np.random.default_rng(3)
    spots = []
    while len(spots) < 23:
        p = rng.uniform(-0.74, 0.74, 2)
        if np.linalg.norm(p) < 0.74 and all(np.linalg.norm(p - q) > 0.235 for q in spots):
            spots.append(p)
    for k, p in enumerate(spots):
        c.path(heap((x + p[0], y + p[1]), 0.15, 45, 0.05, 60 + k, stiff=0.12), color=INKS[k % 8], width=0.8)


def cross_(c, x, y):
    for s in (1, -1):
        for d in (1, -1):
            pts = [(x + s * (0.13 + 0.2 * abs(u) ** 1.6), y + d * 0.88 * abs(u)) for u in np.linspace(0, 1, 12)]
            c.path(pts, color=DNA, width=8.5)
            c.circle(pts[-1], 0.145, fill=DNA, color=None)
    c.circle((x, y), 0.17, fill=tint(DNA, 0.55), color=None)


STEPS = ((pair, "one pair", "1", 1), (lambda c, x, y: helix(c, x - 0.95, y, 1.9, turns=1.0, high=0.42), "one turn", "10.5", 1), (lambda c, x, y: bead(c, x, y, 0.72, width=3.4), "a bead", "147", 1),
         (string, "five beads", "1000", 0), (fifty, "a heap of 50", "10,000", 0), (one_loop, "a loop", "185,000", 0), (ten_loops, "ten loops", "2 million", 0),
         (territory, "a chromosome", "135 million", 0), (nucleus, "a nucleus", "6200 million", 0), (cross_, "two copies: an X", "270 million", 0))


@figure("b3-03-ten-steps-of-scale", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Ten small pictures: one pair, one turn of the helix with 10.5 pairs, a bead with 147, five beads with 1000, a heap of 50 beads with 10,000, a loop with 185,000, ten loops with 2 million, a chromosome with 135 million, a nucleus with 6200 million, and an X of two copies with 270 million pairs. The first three have a green bar, the others a brown one.")
def ten_steps(c):
    page(c, FULL, 3.0)
    for k, (draw, name, pairs, known) in enumerate(STEPS):
        x0, y0 = 0.1 + 2.66 * (k % 5), 3.85 - 3.75 * (k // 5)
        ink = KNOWN if known else SEEN
        panel(c, x0, y0, x0 + 2.56, y0 + 3.62)
        c.segment((x0 + 0.25, y0 + 1.1), (x0 + 2.31, y0 + 1.1), color=ink, width=3)
        draw(c, x0 + 1.28, y0 + 2.4)
        words(c, x0 + 1.28, y0 + 0.75, name)
        words(c, x0 + 1.28, y0 + 0.3, pairs, colour=ink)

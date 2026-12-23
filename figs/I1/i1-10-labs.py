"""I1, Chapter 10, the two labs: rings and chains of paper, and two cups with cabbage water."""

import math

import numpy as np
from _i1_10 import MARK, UP, page
from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

PAPER = "#C98A1B"
JUICE, PINK = "#7D6BB3", "#E58CB4"                     # what we expect: blue violet in tap water, pink in sparkling water


def link(c, p, a, color=PAPER, flat=False, size=0.4):
    """One loop of paper at p, with its long side in the direction a (degrees). A flat one is seen from its edge."""
    u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
    v = np.array((-u[1], u[0]))
    w = 0.13 * size / 0.4 if flat else 0.27 * size / 0.4
    pts = [np.array(p) + size * math.cos(t) * u + w * math.sin(t) * v for t in np.linspace(0, 2 * math.pi, 33)]
    c.path(pts, color=color, width=2.6, closed=True)


def arrow(c, x, y, words):
    c.arrow((x, y), (x + 0.75, y), color="muted", width=1.8)
    c.text((x + 0.37, y + 0.35), words, pos="center", gap=0, size="small", color="muted")


@figure("i1-10-lab-paper-rings", size=(FULL, 2.2), kind="drawing",
        alt="Left, a closed ring of eight paper links. Middle, one link lies beside it, cut open, and an open row of seven is left. Right, three rows of seven and three new "
            "links in another colour make one chain of 24 links that runs to and fro.")
def rings(c):
    page(c, FULL, 2.2)
    r, y = 0.86, 3.2
    for i in range(8):
        a = 45 * i
        link(c, (1.5 + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))), a + 90, flat=i % 2 == 1)
    arrow(c, 3.0, y, "cut")
    x = 5.35
    for i in range(1, 8):
        a = 45 * i
        link(c, (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))), a + 90, flat=i % 2 == 1)
    # the piece that was taken out, open
    c.path([(x + 1.42 + 0.27 * math.cos(t), y + 0.4 * math.sin(t)) for t in np.linspace(0.55, 2 * math.pi - 0.35, 28)], color="muted", width=2.6)
    arrow(c, 7.3, y, "join")
    # 24 links along a path of three rows and two turns, with the third new link at the end
    d, x0, x1, n = 0.56, 8.75, 8.75 + 6 * 0.56, 0
    for row in range(3):
        yy = y + 1.05 - 1.05 * row
        for i in range(7):
            link(c, (x0 + d * i, yy), 0, flat=(i + row) % 2 == 1, size=0.36)
            n += 1
        if row < 2:
            q = 1 if row == 0 else -1
            link(c, ((x1 if q == 1 else x0) + q * 0.42, yy - 0.525), 90, UP, size=0.52)
            n += 1
    link(c, (x1 + d, y - 1.05), 0, UP, flat=True, size=0.36)
    assert n + 1 == 24
    for x, top, low in ((1.5, "8 links", "a closed ring"), (5.35, "7 links", "two free ends"), (10.45, "24 links", "one long chain")):
        c.text((x, 1.0), top, pos="center", gap=0, size="normalsize")
        c.text((x, 0.45), low, pos="center", gap=0, size="small", color="muted")
    c.text((10.45, 5.05), "blue: three new links", pos="center", gap=0, size="small", color=UP)


def cup(c, x, y, colour, name, bubbles=0):
    low, high, w0, w1 = y, y + 2.35, 0.72, 0.98
    level = y + 1.75
    w = w0 + (w1 - w0) * (level - low) / (high - low)
    c.polygon([(x - w0, low), (x + w0, low), (x + w, level), (x - w, level)], fill=colour, color=None)
    for i in range(bubbles):
        c.circle((x - 0.55 + 0.37 * (i * 7 % 4) + 0.05 * (i % 3), y + 0.22 + 0.2 * (i * 3 % 7)), 0.05 + 0.015 * (i % 2), n=16, fill="white", color=None)
    c.path([(x - w1, high), (x - w0, low), (x + w0, low), (x + w1, high)], color="#5B6B7A", width=1.8)
    c.text((x, y - 0.35), name, pos="center", gap=0, size="small")


@figure("i1-10-lab-cabbage-and-bubbles", size=(FULL, 2.15), kind="drawing",
        alt="Four open cups. In the evening the cup STILL is blue violet and the cup FIZZ, full of small bubbles, is pink. In the next morning both cups are blue violet and no "
            "bubbles are left.")
def cabbage(c):
    page(c, FULL, 2.15)
    for x, title, fizz, bubbles in ((3.1, "evening", PINK, 11), (10.3, "next morning", JUICE, 0)):
        c.text((x, 5.0), title, pos="center", gap=0, size="normalsize")
        cup(c, x - 1.4, 1.5, JUICE, "STILL")
        cup(c, x + 1.4, 1.5, fizz, "FIZZ", bubbles)
        for q in (-1.4, 1.4):
            c.text((x + q, 0.65), "pink" if fizz == PINK and q > 0 else "blue violet", pos="center", gap=0, size="small", color="muted")
    for u in (4.2, 4.5, 4.8):
        c.arrow((u, 4.0), (u, 4.55), color=MARK, width=1.1)
    c.arrow((6.1, 2.6), (7.35, 2.6), color="muted", width=1.8)
    c.text((6.72, 2.95), "a night", pos="center", gap=0, size="small", color="muted")
    c.text((6.72, 0.2), "expected, not photographed", pos="center", gap=0, size="small", color="muted")

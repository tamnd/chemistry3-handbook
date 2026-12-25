"""T1, Chapter 11, Section 2. Who goes round the loop: a hand with a slide rule, a computer with cards, a screen of today."""

from _t1 import GREY, MARK, ROUND, page, tint, words
from _t1_02 import card
from _t1_11 import REACT, RED

from chb.figlib import FULL, figure

H = 3.15
WOOD = "#B08D57"


def slide_rule(c, x, y, w=3.0, h=0.72):
    """Two outer strips, a tongue that is pulled out to the right, and the glass with its line. The scales are logarithmic."""
    import math
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, width=1.0, fill=tint(WOOD, 0.5))
    pull = w * 0.86 * math.log10(1.3)
    c.path([(x + pull, y + 0.23), (x + w + pull, y + 0.23), (x + w + pull, y + h - 0.23), (x + pull, y + h - 0.23)], closed=True, width=0.8, fill="white")
    for k in range(1, 11):
        u = x + 0.07 * w + 0.86 * w * math.log10(k)
        c.segment((u, y + h), (u, y + h - 0.14), width=0.7, layer=MARK)
        c.segment((u, y), (u, y + 0.14), width=0.7, layer=MARK)
        c.segment((u + pull, y + 0.23), (u + pull, y + 0.36), width=0.7, layer=MARK)
    g = x + 0.07 * w + 0.86 * w * math.log10(5)
    c.path([(g - 0.25, y - 0.08), (g + 0.25, y - 0.08), (g + 0.25, y + h + 0.08), (g - 0.25, y + h + 0.08)], closed=True, color=REACT, width=0.9, fill=tint(REACT, 0.8), opacity=0.45, layer=MARK)
    c.segment((g, y - 0.08), (g, y + h + 0.08), color=RED, width=0.8, layer=MARK)


def sheet(c, x, y, w, h, rows):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, width=1.0, fill="white")
    for k in range(1, rows):
        c.segment((x, y + h * k / rows), (x + w, y + h * k / rows), color="light", width=0.8)
    for k in (1, 2):
        c.segment((x + w * k / 3, y), (x + w * k / 3, y + h), color="light", width=0.8)


def machine(c, x, y):
    """A cabinet with two reels of tape, and a stack of cards beside it."""
    c.path([(x, y), (x + 1.9, y), (x + 1.9, y + 2.7), (x, y + 2.7)], closed=True, width=1.1, fill=tint(GREY, 0.7))
    for k in (0, 1):
        c.circle((x + 0.52 + 0.86 * k, y + 2.05), 0.36, width=1.0, fill="white")
        c.circle((x + 0.52 + 0.86 * k, y + 2.05), 0.12, width=0.8, fill=tint(GREY, 0.3))
    for i in range(6):
        for j in range(3):
            c.circle((x + 0.35 + 0.24 * i, y + 1.25 - 0.28 * j), 0.05, color=None, fill=RED if (i * 3 + j * 5) % 4 == 0 else tint(GREY, 0.2))
    for k in range(4):
        u, v = x + 2.25 + 0.08 * k, y + 0.12 * k
        c.path([(u, v), (u + 1.1, v), (u + 1.1, v + 0.62), (u + 0.12, v + 0.62), (u, v + 0.5)], closed=True, width=0.8, fill=tint(WOOD, 0.75))
    for i in range(5):
        for j in range(2):
            if (i + j) % 3:
                c.path([(u + 0.2 + 0.17 * i, v + 0.14 + 0.2 * j), (u + 0.26 + 0.17 * i, v + 0.14 + 0.2 * j), (u + 0.26 + 0.17 * i, v + 0.27 + 0.2 * j), (u + 0.2 + 0.17 * i, v + 0.27 + 0.2 * j)],
                       closed=True, color=None, fill="ink")


def screen(c, x, y):
    c.rounded_rect(x, y + 0.45, x + 2.9, y + 2.6, 0.12, width=1.1, fill=tint(GREY, 0.75))
    c.path([(x + 0.15, y + 0.6), (x + 2.75, y + 0.6), (x + 2.75, y + 2.45), (x + 0.15, y + 2.45)], closed=True, width=0.7, fill="white")
    c.path([(x - 0.3, y + 0.15), (x + 3.2, y + 0.15), (x + 2.9, y + 0.45), (x, y + 0.45)], closed=True, width=1.0, fill=tint(GREY, 0.6))
    v = [2.0 * 0.62 ** k for k in range(12)]
    c.path([(x + 0.4 + 0.18 * k, y + 0.85 + 1.35 * (1 - t / 2.0)) for k, t in enumerate(v)], color=REACT, width=1.6)
    c.segment((x + 0.4, y + 2.24), (x + 2.6, y + 2.24), color="muted", width=0.7, dash="dashed")


def turn(c, x, y, r=0.42):
    """A round arrow."""
    import math
    pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(60, -245, -5)]
    c.path(pts, color=ROUND, width=1.8, arrow="->")


@figure("t1-11-history-first-flow-sheets", size=(FULL, H), kind="story",
        alt="Three panels. By hand: a slide rule and a sheet with a table. With the first programs, from the middle of the 1950s: a cabinet with reels of tape, and a stack of punched cards. Today: a computer with a screen on which a curve climbs to a level line. Below each of them is the same round arrow, which means go round.")
def way(c):
    page(c, FULL, H)
    for k, (t, n) in enumerate((("by hand", "slide rule and paper"), ("the first programs", "from the 1950s on"), ("today", "a program on a desk"))):
        x0 = 0.1 + 4.48 * k
        card(c, x0, 0.15, x0 + 4.3, 7.85, t)
        words(c, x0 + 2.15, 6.95, n, colour="mutedtext")
        turn(c, x0 + 1.1, 0.95)
        words(c, x0 + 1.75, 0.95, "go round", pos="right", gap=0, colour=ROUND)
    sheet(c, 0.75, 3.75, 2.9, 2.6, 6)
    slide_rule(c, 0.35, 2.25)
    machine(c, 4.8, 2.6)
    screen(c, 9.8, 2.8)

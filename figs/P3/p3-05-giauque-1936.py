"""P3, Chapter 5, fig:low-giauque. Four steps of William Giauque (giauque1949, giauque1936)."""

import math

from _p3_05 import COPPER, ENTROPY, GREY, HEAT, ICE, STOCK, WORK, ball, page, rect, spring, thimble, tint, words

from chb.figlib import FULL, figure


@figure("p3-05-giauque-1936", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Four panels. 1924: a coil of wire round a salt, the idea of a magnet that cools. 1933: a thermometer with its thread near the bottom, below one kelvin. 1936: a vessel with ice, measured from 15 to 273 K with John Stout. "
            "1949: a medal, the Nobel Prize.")
def story(c):
    page(c, FULL, 2.7)
    texts = (("1924", "an idea: cool", "with a magnet"), ("1933", "it works:", "below 1 K"), ("1936", "ice from 15 K,", "with John Stout"), ("1949", "the Nobel", "Prize"))
    for k, (year, a, b) in enumerate(texts):
        x = 1.75 + 3.33 * k
        rect(c, x - 1.55, 0.1, x + 1.55, 6.7, "white", "muted", 0.9)
        words(c, x, 6.25, year, ENTROPY)
        words(c, x, 1.15, a)
        words(c, x, 0.65, b)
        if k < 3:
            c.arrow((x + 1.57, 3.8), (x + 1.77, 3.8), color="ink", width=1.2)
    x = 1.75
    rect(c, x - 0.32, 2.7, x + 0.32, 4.9, tint(WORK, 0.75), "ink", 0.9)
    spring(c, (x, 2.3), (x, 5.3), 8, 0.75, 1.8, COPPER)
    words(c, x, 1.95, "salt in a coil", "mutedtext", size="footnotesize")
    x += 3.33
    rect(c, x - 0.16, 2.9, x + 0.16, 5.5, "white", "ink", 1.0)
    rect(c, x - 0.16, 2.9, x + 0.16, 3.15, HEAT, None)
    ball(c, x, 2.65, 0.34, HEAT)
    for n in range(5):
        y = 3.35 + 0.5 * n
        c.segment((x + 0.16, y), (x + 0.38, y), color="ink", width=0.9)
        words(c, x + 0.45, y, f"{n + 1} K", pos="right", size="footnotesize")
    x += 3.33
    thimble(c, x, 2.4, 1.15, wires=0.6)
    rect(c, x - 0.57, 2.52, x + 0.57, 4.3, ICE, "muted", 0.7)
    words(c, x, 3.4, "ice", "ink")
    x += 3.33
    for d in (-1, 1):
        c.path([(x + 0.12 * d, 4.4), (x + 0.75 * d, 5.7), (x + 0.3 * d, 5.7), (x - 0.12 * d, 4.7)], closed=True, fill=tint(WORK, 0.35), color="ink", width=0.8)
    ball(c, x, 3.55, 1.0, "#F2CF63")
    c.circle((x, 3.55), 0.82, n=48, color=STOCK, width=0.8)
    for i in range(5):
        u = math.pi / 2 + 2 * math.pi * i / 5
        c.segment((x, 3.55), (x + 0.5 * math.cos(u), 3.55 + 0.5 * math.sin(u)), color=STOCK, width=1.6)
    assert GREY

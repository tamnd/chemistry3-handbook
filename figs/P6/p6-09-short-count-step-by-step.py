"""P6, Chapter 9, fig:lef-step-by-step. Two lines for each molecule, four settings, three of eight pass."""

from _p6_09 import (
    FULL,
    GREY,
    MANY,
    STORE,
    WAY,
    arrow,
    card,
    elements,
    hatch,
    page,
    rect,
    words,
)
from chb.figlib import figure

COLOURS = "real"


@figure("p6-09-short-count-step-by-step", size=(FULL, 2.6), kind="drawing",
        alt="Three steps with arrows. Step 1: a piece of the net with one oxygen atom and its four lines; a molecule owns the half of each "
            "line, so two whole lines. Step 2: two lines with two places each, four settings. Step 3: a bar of sixteen fields, six are "
            "good, three of eight. Below: four times three eighths is three halves.")
def f(c):
    page(c, FULL, 2.6)
    for x, a in ((2.0, "1. two lines for each"), (6.7, "2. four settings"), (11.35, "3. three of eight pass")):
        words(c, x, 6.2, a, color=STORE)
    x, y, a = 2.0, 3.85, 1.7
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        c.segment((x, y), (x + 0.5 * a * dx, y + 0.5 * a * dy), color=WAY, width=3.0)
        c.segment((x + 0.5 * a * dx, y + 0.5 * a * dy), (x + 0.8 * a * dx, y + 0.8 * a * dy), color=GREY, width=1.0, dash="dashed")
    elements.atom(c, (x, y), "O", r=0.25, show="none")
    words(c, x, 1.95, r"$4\times\frac12 = 2$ lines")
    for i in range(4):
        u, v = 5.25 + 2.0 * (i % 2), 5.1 - 1.6 * (i // 2)
        for line, first in ((0, i % 2 == 0), (1, i < 2)):
            z = v - 0.5 * line
            c.segment((u, z), (u + 0.95, z), color=WAY, width=1.0)
            elements.atom(c, (u + (0.25 if first else 0.7), z), "H", r=0.12, show="none")
            for e in (u, u + 0.95):
                c.circle((e, z), 0.08, color=elements.colour("O"), fill=elements.colour("O"), width=0.4)
    words(c, 6.7, 1.95, r"$2\times2 = 4$ settings")
    for i in range(16):
        u, v = 10.05 + 0.65 * (i % 4), 5.2 - 0.62 * (i // 4)
        ok = i in (1, 2, 4, 7, 9, 14)
        rect(c, u, v - 0.24, u + 0.52, v + 0.24, color=MANY if ok else GREY, fill=MANY if ok else GREY, k=0.6 if ok else 0.93, width=0.7)
        if ok:
            hatch(c, u, v - 0.24, u + 0.52, v + 0.24)
    words(c, 11.35, 1.95, r"$\frac{6}{16} = \frac38$ are good")
    for u in (4.0, 8.85):
        arrow(c, (u, 3.85), (u + 0.75, 3.85), color=STORE, width=1.5)
    card(c, 3.4, 0.25, 10.0, 1.25, r"$4\times\frac38 = \frac32$ ways for each molecule", color=MANY)
    assert 4 * 6 / 16 == 1.5

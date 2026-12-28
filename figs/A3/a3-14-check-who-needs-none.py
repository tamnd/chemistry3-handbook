"""A3, Chapter 14: check who needs none."""

from _a3_14 import (
    ANALYTE,
    GREY,
    INK,
    METAL,
    WATER,
    bubble,
    coin,
    lines,
    page,
    person,
    rect,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-14-check-who-needs-none", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Four panels with a person and a wish each. A: a coin with the year 1960, is it nickel? B: a bag, does it hold the "
            "kilogram that it promises? C: a tray with 300 wells, how much iron is in each? D: a jar of honey, is this honey good?")
def check_who_needs_none(c):
    page(c, FULL, 2.7)
    for k, (t, rows, colour) in enumerate((("A", ["My coin says 1960.", "Is it nickel?"], "#0F6868"), ("B", ["Does this bag hold", "the full kilogram?"], "#B45309"),
                                           ("C", ["Water from 300 wells.", "How much iron?"], "#1D4ED8"), ("D", ["Is this", "honey good?"], "#86198F"))):
        x, y = 0.2 + 6.65 * (k % 2), 3.55 - 3.3 * (k // 2)
        c.rounded_rect(x, y, x + 6.4, y + 3.05, 0.15, color=METAL, width=0.9)
        words(c, x + 0.35, y + 2.65, t)
        person(c, x + 1.15, y + 0.2, colour, 0.9)
        bubble(c, x + 2.3, y + 1.6, x + 6.25, y + 2.85, (x + 1.75, y + 1.35), colour)
        lines(c, x + 4.27, y + 2.44, rows)
        if k == 0:
            coin(c, x + 4.3, y + 0.8, 0.55, word="1960")
        elif k == 1:
            c.polygon([(x + 3.75, y + 0.2), (x + 4.85, y + 0.2), (x + 4.75, y + 1.4), (x + 3.85, y + 1.4)], fill=tint("#A16207", 0.7), color=INK, width=1.1)
            words(c, x + 4.3, y + 0.75, "1 kg")
        elif k == 2:
            for i in range(12):
                for j in range(4):
                    c.circle((x + 2.9 + 0.26 * i, y + 0.38 + 0.26 * j), 0.09, fill=WATER, color=ANALYTE, width=0.7)
        else:
            c.rounded_rect(x + 3.8, y + 0.2, x + 4.8, y + 1.1, 0.12, color=INK, width=1.1, fill="#F6C453")
            rect(c, x + 3.75, y + 1.1, x + 4.85, y + 1.3, tint(GREY, 0.5))

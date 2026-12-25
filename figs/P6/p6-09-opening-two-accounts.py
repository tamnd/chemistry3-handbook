"""P6, Chapter 9, fig:lef-opening. Two accounts of one mole of steam, and the gap between them."""

from _p6_09 import (
    FROM_HEATS,
    FROM_LIGHT,
    FULL,
    GAP,
    GREY,
    HEATS,
    LIGHT,
    LINES,
    MANY,
    PARTS,
    SMALL,
    hatch,
    page,
    rect,
    words,
)
from chb.figlib import figure


@figure("p6-09-opening-two-accounts", size=(FULL, 2.75), kind="drawing",
        alt="Two bills side by side. Left, from the heats: the ice gets warm 37.95, the ice melts 21.99, the water gets warm 6.59, the "
            "water becomes steam 147.61, the steam is pressed together minus 28.70, sum 185.44. Right, from the spectrum: flying 144.91, "
            "turning 43.77, shaking 0.03, sum 188.71. A hatched field between them has the words: 3.27 are missing.")
def f(c):
    page(c, FULL, 2.75)
    for x0, color, title, rows, total in (
            (0.2, HEATS, "with a heater, from 0 K", list(zip(("the ice gets warm", "the ice melts", "the water gets warm",
             "the water becomes steam", "the steam is pressed"), LINES)), FROM_HEATS),
            (7.75, LIGHT, "with light, from one molecule", list(zip(("the molecules fly", "they turn", "they shake"), PARTS)), FROM_LIGHT)):
        rect(c, x0, 0.75, x0 + 5.5, 6.7, color=color, fill=color, k=0.93, width=1.0)
        words(c, x0 + 2.75, 6.25, title, color=color)
        c.segment((x0 + 0.25, 5.85), (x0 + 5.25, 5.85), color=color, width=0.8)
        for i, (s, v) in enumerate(rows):
            y = 5.4 - 0.62 * i
            words(c, x0 + 0.3, y, s, pos="right")
            words(c, x0 + 5.2, y, f"{v:.2f}".replace("-", "$-$"), pos="left")
        c.segment((x0 + 3.6, 2.45), (x0 + 5.25, 2.45), width=0.8)
        words(c, x0 + 0.3, 1.95, "steam at 25 °C, 1 bar", pos="right")
        words(c, x0 + 5.2, 1.95, r"\textbf{" + f"{total:.2f}" + "}", pos="left", color=color)
    rect(c, 5.85, 1.35, 7.6, 2.55, color=MANY, fill="white", k=0.0, width=0.9)
    hatch(c, 5.85, 1.35, 7.6, 2.55, color=MANY, step=0.32, width=0.25)
    words(c, 6.72, 2.95, "missing", color=MANY)
    words(c, 6.72, 1.95, f"{GAP:.2f}", color=MANY)
    words(c, 6.73, 0.3, "all numbers in J/(K mol)", size=SMALL, color=GREY)

"""E1, Chapter 11, fig:led-button-cell-locked. A round battery in an open drawer, behind a loose lid, behind a screwed lid and in a closed box up high."""

from _e1 import page
from _e1_11 import box, cross, tick, words

from chb.figlib import FULL, figure, tint

METAL = "#C7CCD4"


def coin(c, x, y, r=0.3):
    c.circle((x, y), r, fill=METAL, color="ink", width=0.9)
    c.circle((x, y), 0.74 * r, color="muted", width=0.6)
    s = 0.28 * r
    c.segment((x - s, y), (x + s, y), width=0.9)
    c.segment((x, y - s), (x, y + s), width=0.9)


@figure("e1-11-button-cell-locked", size=(FULL, 1.75), kind="drawing",
        alt="Four pictures of a round battery. Loose in an open drawer: red cross. A remote control whose lid opens without a screw: red cross. A remote control "
            "whose lid has a screw: green tick. A closed jar on a high shelf: green tick.")
def button(c):
    page(c, FULL, 1.75)
    names = (["loose in", "a drawer"], ["a lid without", "a screw"], ["a lid with", "a screw"], ["closed and", "out of reach"])
    for k, name in enumerate(names):
        words(c, 1.67 + 3.37 * k, 0.6, name)
    x = 1.67
    c.path([(x - 1.35, 1.6), (x + 1.35, 1.6), (x + 1.1, 2.7), (x - 1.1, 2.7)], closed=True, color="ink", width=1.0, fill="#F5EBDD")
    box(c, x - 1.35, 1.25, x + 1.35, 1.6, fill="#D6B98C")
    c.segment((x - 0.25, 1.42), (x + 0.25, 1.42), width=2.2)
    coin(c, x - 0.35, 2.15)
    coin(c, x + 0.45, 2.3, 0.24)
    cross(c, x + 1.2, 3.55, 0.26)
    for k in (1, 2):
        x = 1.67 + 3.37 * k
        c.rounded_rect(x - 0.75, 1.25, x + 0.6, 3.95, 0.18, color="ink", width=1.0, fill="#3F3F46")
        if k == 1:
            c.rounded_rect(x - 0.5, 1.5, x + 0.35, 2.6, 0.1, color="ink", width=0.9, fill="#E4E4E7")
            coin(c, x - 0.07, 2.05, 0.32)
            c.path([(x + 0.7, 1.45), (x + 1.35, 1.65), (x + 1.35, 2.75), (x + 0.7, 2.55)], closed=True, color="ink", width=0.9, fill="#71717A")
            cross(c, x + 1.2, 3.55, 0.26)
        else:
            c.rounded_rect(x - 0.5, 1.5, x + 0.35, 2.6, 0.1, color="white", width=0.9, fill="#71717A")
            c.circle((x - 0.07, 1.75), 0.13, fill="#E4E4E7", color="ink", width=0.7)
            c.segment((x - 0.16, 1.75), (x + 0.02, 1.75), width=1.1)
            tick(c, x + 1.2, 3.45, 0.26)
        for i in range(2):
            for j in range(2):
                c.circle((x - 0.32 + 0.5 * i, 3.0 + 0.45 * j), 0.13, fill=tint("#71717A", 0.4), color=None)
    x = 1.67 + 3.37 * 3
    box(c, x - 1.4, 1.95, x + 1.4, 2.15, fill="#D6B98C")
    c.rounded_rect(x - 0.65, 2.15, x + 0.45, 3.3, 0.12, color="ink", width=1.0, fill="#F1F5F9")
    box(c, x - 0.6, 3.3, x + 0.4, 3.6, fill="#71717A")
    coin(c, x - 0.3, 2.45, 0.22)
    coin(c, x + 0.12, 2.5, 0.22)
    tick(c, x + 1.1, 3.45, 0.26)

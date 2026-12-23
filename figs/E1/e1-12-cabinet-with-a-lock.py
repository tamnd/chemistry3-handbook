"""E1, Chapter 12, fig:pil-cabinet. A cabinet that hangs high, in a dry room, with a lock, and a child below it."""

from _e1 import page
from _e1_12 import STRUT, block, person, tint, words

from chb.figlib import FULL, figure

WOOD, DARK = "#E9DCC3", "#8A7A5C"
PACKS = ((3.75, 3.85, 1.0, 0.95, "#1D4ED8"), (4.95, 3.85, 0.75, 1.15, "#B3471B"), (5.9, 3.85, 0.95, 0.8, "#5B3E8C"), (3.8, 2.4, 0.85, 1.0, "#0F6868"), (4.85, 2.4, 1.05, 0.75, "#B45309"))


@figure("e1-12-cabinet-with-a-lock", size=(FULL, 2.45), kind="drawing",
        alt="An open cabinet hangs high on a wall. On its two shelves stand packs, each with its leaflet beside it. Its door, on the right, has a lock and on the inside a paper with the words: poison "
            "centre, and room for a number. A child stands on the floor below and does not reach it.")
def cabinet(c):
    page(c, FULL, 2.45)
    c.segment((0.1, 0.15), (13.36, 0.15), color="ink", width=1.0)
    person(c, (1.6, 0.18), 0.33, dress="#E8B84A")
    words(c, 1.6, 3.55, "out of")
    words(c, 1.6, 3.13, "her reach")
    block(c, 3.4, 2.1, 7.4, 5.6, color=DARK, width=2.2, fill=tint(WOOD, 0.55))
    c.segment((3.4, 3.8), (7.4, 3.8), color=DARK, width=2.0)
    for x, y, w, h, col in PACKS:
        y += 0.0 if y > 3 else -0.25
        block(c, x, y, x + w, y + h, color=col, width=0.9, fill="white")
        block(c, x, y + h - 0.35, x + w, y + h - 0.08, color=None, fill=tint(col, 0.45))
        c.segment((x + 0.12, y + 0.35), (x + w - 0.12, y + 0.35), color=col, width=0.7)
        block(c, x + w - 0.02, y, x + w + 0.08, y + 0.8 * h, color="muted", width=0.5, fill="white")
    c.path([(7.4, 2.1), (9.9, 1.65), (9.9, 6.05), (7.4, 5.6)], closed=True, color=DARK, width=1.6, fill=WOOD)
    c.path([(7.75, 3.55), (9.45, 3.42), (9.45, 5.02), (7.75, 4.92)], closed=True, color="ink", width=0.7, fill="white")
    for y, t in ((4.62, "poison"), (4.2, "centre:")):
        c.text((8.6, y), STRUT + t, pos="center", gap=0)
    c.segment((7.95, 3.78), (9.25, 3.72), color="muted", width=0.8)
    c.circle((9.6, 2.9), 0.15, color="ink", width=0.8, fill="#C9A227")
    block(c, 9.57, 2.72, 9.63, 2.92, color=None, fill="ink")
    c.segment((9.78, 2.9), (10.35, 2.9), color="ink", width=0.7)
    words(c, 10.45, 2.9, "a lock", pos="right")
    words(c, 10.3, 5.1, "each thing in its", pos="right")
    words(c, 10.3, 4.68, "first pack, with", pos="right")
    words(c, 10.3, 4.26, "the leaflet", pos="right")
    words(c, 5.4, 1.45, "high, in a dry room")

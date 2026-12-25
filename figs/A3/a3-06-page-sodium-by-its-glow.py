"""A3, Chapter 6, fig:flm-page-sodium. The instrument of the page to read, seen from the marked line."""

from _a3 import page, tint
from _a3_06 import GLASS, STEEL, burner, flame, words

from chb.figlib import FULL, figure

H = 2.8
RED = "#BE123C"


def sign(c, x, y, what, r=0.62):
    """A sign: a red square on its corner, with a flame or a bottle in it."""
    c.polygon([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], fill="white", color=RED, width=2.0)
    if what == "flame":
        flame(c, x, y - 0.27, 0.34, 0.6, fill="#111827", edge="#111827", core=False)
        c.segment((x - 0.2, y - 0.31), (x + 0.2, y - 0.31), color="#111827", width=1.3)
    else:
        c.rounded_rect(x - 0.13, y - 0.3, x + 0.13, y + 0.18, 0.08, fill="#111827", color="#111827")
        c.polygon([(x - 0.05, y + 0.16), (x + 0.05, y + 0.16), (x + 0.05, y + 0.32), (x - 0.05, y + 0.32)], fill="#111827", color="#111827")


@figure("a3-06-page-sodium-by-its-glow", size=(FULL, H), kind="drawing",
        alt="A laboratory. On the left a gas bottle stands at the wall and is held by a chain, with the sign for gas under pressure beside it. On a bench stands an instrument with a flame behind a shield and the sign for things that burn. "
            "A thin tube goes from it into a cup of water, and a screen shows the reading. A line on the floor marks the place of the visitors.")
def room(c):
    page(c, FULL, H)
    c.segment((0.3, 0.9), (13.2, 0.9), color="muted", width=1.2)
    c.segment((0.3, 0.9), (0.3, 6.6), color="muted", width=1.2)
    c.rounded_rect(0.7, 0.9, 1.5, 4.0, 0.3, fill=tint(STEEL, 0.6), color=STEEL, width=1.2)
    c.polygon([(1.0, 4.0), (1.2, 4.0), (1.2, 4.35), (1.0, 4.35)], fill=STEEL, color=STEEL)
    c.path([(0.3, 3.1), (0.7, 3.0), (1.1, 2.92), (1.5, 3.0), (0.3, 3.32)], color="ink", width=1.3, dash="dotted")
    words(c, 1.75, 3.05, "chain", pos="right")
    sign(c, 1.1, 5.4, "bottle")
    c.path([(1.1, 4.35), (1.1, 4.55), (2.9, 4.55), (2.9, 2.75), (4.0, 2.75)], color=STEEL, width=1.2)
    c.polygon([(3.2, 2.1), (10.9, 2.1), (10.9, 2.3), (3.2, 2.3)], fill=tint("#B45309", 0.6), color="#B45309", width=0.8)
    for x in (3.5, 10.6):
        c.segment((x, 0.9), (x, 2.1), color="#B45309", width=2.0)
    c.rounded_rect(4.0, 2.3, 6.7, 5.7, 0.15, fill=tint(STEEL, 0.85), color=STEEL, width=1.2)
    burner(c, 5.35, 3.35, 0.7, 0.36)
    flame(c, 5.35, 3.35, 0.8, 1.6, fill="#FDE047")
    c.rounded_rect(4.45, 3.0, 6.25, 5.3, 0.1, color="#0F6868", width=1.6)
    words(c, 5.35, 6.05, "flame behind a shield", color="#0F6868")
    sign(c, 7.65, 5.0, "flame")
    c.polygon([(7.25, 2.3), (7.95, 2.3), (8.05, 3.1), (7.15, 3.1)], fill=GLASS, color=STEEL, width=1.0)
    c.path([(6.7, 3.2), (7.2, 3.75), (7.6, 3.6), (7.62, 2.5)], color="ink", width=1.0, smooth=True)
    words(c, 8.2, 2.65, "water", pos="right")
    c.rounded_rect(8.7, 3.2, 10.6, 4.6, 0.1, fill="white", color=STEEL, width=1.3)
    c.path([(9.65, 2.3), (9.65, 3.2)], color=STEEL, width=2.0)
    words(c, 9.65, 3.9, "150")
    words(c, 9.65, 5.0, "reading", color="mutedtext")
    c.path([(11.5, 0.9), (12.0, 0.35)], color=RED, width=2.4)
    words(c, 12.3, 1.75, "visitors stay", "behind the line")
    words(c, 0.4, 0.4, "a drawing without sizes", pos="right", color="mutedtext")

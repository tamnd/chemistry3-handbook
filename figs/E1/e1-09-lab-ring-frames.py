"""E1, Chapter 9, fig:scl-lab-frames. The lab with three waters in four frames."""

from _e1 import WATER, page
from _e1_09 import IRON, STONE, drop
from _e1_09b import frame

from chb.figlib import FILL, FULL, MAIN, figure, tint


def dish(c, x, y, w=2.3):
    """A shallow glass dish from the side."""
    c.path([(x, y + 0.35), (x + 0.3, y), (x + w - 0.3, y), (x + w, y + 0.35)], color=IRON, width=1.6)


@figure("e1-09-lab-ring-frames", size=(FULL, 2.2), kind="drawing",
        alt="Four frames. One: three glass dishes, each with a flat pool and one drop of tap water, bottled water or rain. Two: a clock and a dish that has "
            "dried, high on a shelf. Three: a pencil draws the rings on paper. Four: safety glasses, and one drop of vinegar falls on "
            "the ring in a dish.")
def frames(c):
    page(c, FULL, 2.2)
    w, g = 3.2, 0.2
    for k, title in enumerate(("a teaspoon, a drop", "a day to dry", "look and draw", "a drop of vinegar")):
        frame(c, 0.04 + k * (w + g), 0.1, w, 4.8, title, k + 1)
    for j, name in enumerate(("tap", "bottle", "rain")):
        y = 3.55 - 1.5 * j
        dish(c, 0.2, y)
        c.path([(0.62, y + 0.05), (1.6, y + 0.05), (1.5, y + 0.2), (0.72, y + 0.2)], closed=True, color=None, fill=tint(WATER, 0.45), layer=FILL)
        c.path([(1.85, y + 0.05), (2.05, y + 0.05), (2.0, y + 0.16), (1.9, y + 0.16)], closed=True, color=None, fill=tint(WATER, 0.3), layer=FILL)
        c.text((1.35, y + 0.72), name)
    x = 3.44
    c.circle((x + 1.6, 3.6), 0.75, color=IRON, width=1.4)
    c.path([(x + 1.6, 4.15), (x + 1.6, 3.6), (x + 1.95, 3.4)], color=IRON, width=1.6)
    c.segment((x + 0.2, 1.4), (x + 3.0, 1.4), color=IRON, width=3)
    dish(c, x + 0.45, 1.5)
    for a, b in ((0.95, 1.75), (2.2, 2.4)):
        c.segment((x + a, 1.6), (x + b, 1.6), color=STONE, width=2.2, layer=MAIN)
    c.text((x + 1.6, 0.8), "out of reach")
    x = 6.84
    c.path([(x + 0.4, 0.6), (x + 2.6, 0.6), (x + 2.6, 4.2), (x + 0.4, 4.2)], closed=True, color=IRON, width=1.0, fill="white", layer=FILL)
    for j, (n, r) in enumerate(((3.6, 0.36), (2.45, 0.33), (1.3, 0.3))):
        c.circle((x + 1.1, n), r, color=STONE, width=(2.4, 1.6, 0.5)[j], fill=None)
        c.circle((x + 1.9, n), 0.13, color=STONE, width=(1.8, 1.2, 0.4)[j], fill=None)
    c.path([(x + 1.95, 1.45), (x + 2.15, 1.65), (x + 3.0, 2.7), (x + 2.8, 2.85), (x + 2.0, 1.75)], closed=True, color="#B45309", width=1.0, fill=tint("#B45309", 0.6), layer=MAIN)
    x = 10.24
    for a in (0.95, 2.05):
        c.rounded_rect(x + a - 0.42, 3.75, x + a + 0.42, 4.35, 0.15, color=IRON, width=1.6, fill=tint(WATER, 0.85), layer=FILL)
    c.segment((x + 1.37, 4.1), (x + 1.63, 4.1), color=IRON, width=1.6)
    drop(c, (x + 1.35, 2.4), 0.2, STONE)
    c.arrow((x + 1.35, 2.1), (x + 1.35, 1.35), color="muted", width=0.9)
    dish(c, x + 0.45, 0.9)
    c.segment((x + 0.95, 1.0), (x + 1.75, 1.0), color=STONE, width=2.2, layer=MAIN)

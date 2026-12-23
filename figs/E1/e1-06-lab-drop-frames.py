"""E1, Chapter 6, fig:pan-lab-frames. The lab with drops on cold pans, in four frames."""

from _e1 import WATER, page
from _e1_06 import STEEL, drop, pan, quad, tint
from _e1_09b import frame

from chb.figlib import FILL, FULL, MARK, figure

COAT, INK = "#3F4650", "#5B6470"


def syringe(c, x, y, s=1.0):
    """A syringe without a needle, tip down, with its tip at (x, y)."""
    c.path([(x - 0.05 * s, y), (x + 0.05 * s, y), (x + 0.08 * s, y + 0.3 * s), (x - 0.08 * s, y + 0.3 * s)], closed=True, color=INK, width=0.8, fill="white", layer=FILL)
    quad(c, x - 0.17 * s, y + 0.3 * s, x + 0.17 * s, y + 1.7 * s, color=INK, width=0.9, fill="white", layer=FILL)
    quad(c, x - 0.15 * s, y + 0.32 * s, x + 0.15 * s, y + 1.15 * s, color=None, fill=tint(WATER, 0.6), layer=FILL)
    c.segment((x, y + 1.2 * s), (x, y + 2.05 * s), color=INK, width=2.0)
    c.segment((x - 0.2 * s, y + 2.05 * s), (x + 0.2 * s, y + 2.05 * s), color=INK, width=2.0)
    c.segment((x - 0.3 * s, y + 1.7 * s), (x + 0.3 * s, y + 1.7 * s), color=INK, width=1.6)


def ruler(c, x, y, w, high=0.42, step=0.12, upright=False):
    """A ruler of paper with its upper left corner at (x, y)."""
    quad(c, x, y - high, x + w, y, color=INK, width=0.8, fill="white", layer=FILL)
    for k in range(int(w / step + 1e-6) + 1):
        c.segment((x + k * step, y), (x + k * step, y - high * (0.6 if k % 5 == 0 else 0.35)), color=INK, width=0.5, layer=MARK)


def glasses(c, x, y):
    """Safety glasses, seen from the front, with their middle at (x, y)."""
    for d in (-0.27, 0.27):
        c.path([(x + d - 0.23, y + 0.15), (x + d + 0.23, y + 0.15), (x + d + 0.17, y - 0.16), (x + d - 0.17, y - 0.16)], closed=True, color=INK, width=1.6, fill=tint(WATER, 0.9), layer=FILL)
        c.segment((x + 1.85 * d, y + 0.13), (x + 2.2 * d, y + 0.2), color=INK, width=1.6)
    c.segment((x - 0.05, y + 0.08), (x + 0.05, y + 0.08), color=INK, width=1.6)


@figure("e1-06-lab-drop-frames", size=(FULL, 2.25), kind="drawing",
        alt="Four frames. One: a syringe without a needle lets drops fall into a cup, and somebody counts them. Two: a pan stands on a table, cold and dry. "
            "Three: one drop falls from a small height onto the pan. A pair of safety glasses is drawn in the two frames with the syringe. Four: a phone looks straight down at the drop and at a paper ruler beside it.")
def frames(c):
    page(c, FULL, 2.25)
    w, g = 3.2, 0.2
    for k, title in enumerate(("count the drops", "cold and dry", "one drop", "from above")):
        frame(c, 0.04 + k * (w + g), 0.1, w, 4.9, title, k + 1)
    x = 0.04
    syringe(c, x + 1.6, 2.3, 0.85)
    c.circle((x + 1.6, 2.02), 0.09, fill=tint(WATER, 0.5), color=WATER, width=0.8)
    c.path([(x + 0.95, 1.75), (x + 1.1, 0.75), (x + 2.1, 0.75), (x + 2.25, 1.75)], color=INK, width=1.6)
    quad(c, x + 1.1, 0.8, x + 2.1, 1.05, color=None, fill=tint(WATER, 0.6), layer=FILL)
    glasses(c, x + 0.75, 3.0)
    c.text((x + 1.6, 0.42), "1 mL: how many?", pos="center")
    for x in (3.44, 6.84):
        c.segment((x + 0.15, 1.2), (x + 3.05, 1.2), color="#7A5226", width=3.0)
        pan(c, x + 0.5, 1.26, 1.5, 0.5, 0.16, STEEL, 0.75)
        c.segment((x + 0.58, 1.45), (x + 1.92, 1.45), color=COAT, width=2.4, layer=MARK)
        for a in (0.4, 2.7):
            c.segment((x + a, 1.15), (x + a, 0.75), color="#7A5226", width=2.4)
    c.text((5.04, 2.9), "no stove", pos="center")
    c.text((5.04, 0.42), "flat on a table", pos="center")
    drop(c, 8.09, 1.49, 105, 0.02)
    syringe(c, 8.09, 2.0, 0.85)
    glasses(c, 9.3, 3.0)
    c.text((8.44, 0.42), "tip 1 cm above it", pos="center")
    x = 10.24
    quad(c, x + 0.85, 3.5, x + 2.35, 3.72, color=INK, width=1.0, fill=COAT, layer=FILL)
    c.circle((x + 1.6, 3.45), 0.1, color=INK, width=0.9, fill="white")
    for d in (-0.75, 0.75):
        c.segment((x + 1.6 + 0.1 * d, 3.32), (x + 1.6 + d, 1.85), color="mutedtext", width=0.7, dash="dashed")
    c.circle((x + 1.6, 1.45), 0.25, fill=tint(WATER, 0.7), color=WATER, width=1.0)
    ruler(c, x + 0.7, 1.12, 1.8, 0.36)
    c.text((x + 1.6, 0.42), "read the width", pos="center")

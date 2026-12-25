"""A3, Chapter 10: misconception weighing."""

from _a3_10 import (
    ANALYTE,
    HEAVY,
    INK,
    LIGHT,
    METAL,
    cross,
    hook,
    ion,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-10-misconception-weighing", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left, with a cross: a molecule with a name tag lies on the pan of a balance. Right, with a hook: three ions of "
            "different size run along a tube toward a clock, and the light one is ahead.")
def misconception_weighing(c):
    page(c, FULL, 2.4)
    for x0, x1, t in ((0.2, 5.6, "it weighs and reads a name"), (6.0, 13.25, "it lets ions run and writes the time")):
        c.rounded_rect(x0, 0.95, x1, 5.85, 0.15, color=METAL, width=0.8)
        words(c, (x0 + x1) / 2, 0.45, t)
    c.polygon([(1.4, 1.5), (4.4, 1.5), (4.0, 2.4), (1.8, 2.4)], fill=tint(METAL, 0.5), color=INK, width=1.0)
    c.segment((2.9, 2.4), (2.9, 2.8), color=INK, width=2.0)
    c.segment((1.7, 2.8), (4.1, 2.8), color=INK, width=2.4)
    words(c, 2.9, 1.95, "195.09")
    c.circle((2.9, 3.2), 0.38, fill=ANALYTE, color=ANALYTE)
    c.rounded_rect(1.8, 3.85, 4.0, 4.4, 0.1, fill="white", color=INK, width=0.8)
    words(c, 2.9, 4.12, "caffeine")
    cross(c, 5.0, 5.25, 0.25)
    c.segment((6.4, 4.9), (11.3, 4.9), color=METAL, width=1.4)
    c.segment((6.4, 1.5), (11.3, 1.5), color=METAL, width=1.4)
    for y, r, x, ink in ((4.3, 0.17, 10.2, LIGHT), (3.2, 0.24, 8.9, ANALYTE), (2.1, 0.32, 8.0, HEAVY)):
        ion(c, x, y, r, ink)
        c.segment((6.6, y), (x - r - 0.1, y), color=ink, width=1.0, dash="dashed")
        c.arrow((x + r + 0.1, y), (x + r + 0.8, y), color=ink, width=1.3)
    c.circle((12.25, 3.2), 0.7, fill="white", color=INK, width=1.4)
    c.segment((12.25, 3.2), (12.25, 3.72), color=INK, width=1.4)
    c.segment((12.25, 3.2), (12.6, 3.0), color=INK, width=1.4)
    words(c, 12.25, 2.1, "µs", "mutedtext")
    hook(c, 12.7, 5.3, 0.25)

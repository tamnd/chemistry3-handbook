"""A3, Chapter 10: three views mass."""

from _a3_10 import (
    ANALYTE,
    DISTURB,
    GREY,
    INK,
    METAL,
    ion,
    lines,
    other,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-10-three-views-mass", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three frames. (a) In the laboratory: a grey box with a small screen that prints a list. (b) What the particles do: "
            "ions fly through an empty tube, one goes on and two hit the wall. (c) On paper: one tall line at 195 on an axis of "
            "mass over charge.")
def three_views_mass(c):
    page(c, FULL, 2.3)
    for k, t in enumerate(("(a) in the laboratory", "(b) what the particles do", "(c) on paper")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.2, 5.6, 0.15, color=METAL, width=0.8)
        words(c, x + 2.1, 0.35, t)
    c.rounded_rect(0.6, 1.5, 3.0, 4.6, 0.15, color=INK, width=1.3, fill=tint(GREY, 0.75))
    c.rounded_rect(0.9, 3.3, 2.2, 4.3, 0.08, color=INK, width=0.9, fill="white")
    c.path([(1.0, 3.45), (1.45, 3.45), (1.5, 4.15), (1.55, 3.45), (2.1, 3.45)], color=ANALYTE, width=1.2)
    c.polygon([(2.4, 1.9), (4.1, 1.9), (4.1, 3.6), (2.4, 3.6)], fill="white", color=INK, width=0.8)
    lines(c, 3.25, 3.25, ["195.1", "138.1", "110.1"])
    for y in (1.7, 4.6):
        c.segment((4.8, y), (8.6, y), color=INK, width=2.4)
    ion(c, 5.2, 3.15, 0.17)
    c.arrow((5.45, 3.15), (8.3, 3.15), color=ANALYTE, width=1.3)
    for s, x in ((1, 6.6), (-1, 7.4)):
        c.path([(5.0 + (x - 5.0) * t / 20, 3.15 + s * (0.25 + 1.0 * (t / 20) ** 2)) for t in range(21)], color=DISTURB, width=1.2, dash="dashed")
        other(c, x, 3.15 + s * 1.27)
    c.segment((9.4, 1.8), (12.9, 1.8), color=INK, width=0.9)
    c.segment((11.8, 1.8), (11.8, 4.7), color=ANALYTE, width=2.4)
    words(c, 11.8, 4.98, "195", ANALYTE)
    words(c, 11.15, 1.4, "$m/z$")

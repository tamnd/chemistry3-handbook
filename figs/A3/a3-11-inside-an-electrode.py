"""A3, Chapter 11: inside an electrode."""

from _a3_11 import (
    ANALYTE,
    GLASS,
    GREY,
    INK,
    METAL,
    WATER,
    lines,
    page,
    screen,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-inside-an-electrode", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A stick cut along its length, standing in a sample. The inner tube ends in a bulb of thin glass, holds a liquid with "
            "constant pH and a silver wire. Around it is a second tube with a strong salt solution, a second silver wire and a "
            "small opening to the sample. Two wires go up to a box with a number.")
def inside_an_electrode(c):
    page(c, FULL, 3.5)
    c.polygon([(0.4, 0.3), (13.0, 0.3), (13.0, 4.0), (0.4, 4.0)], fill=WATER, color=None, layer=0)
    c.segment((0.4, 4.0), (13.0, 4.0), color=METAL, width=0.8)
    c.polygon([(5.2, 1.75), (8.2, 1.75), (8.2, 6.6), (5.2, 6.6)], fill=tint(GREY, 0.75), color=INK, width=1.4, layer=1)
    c.polygon([(6.0, 1.6), (7.4, 1.6), (7.4, 7.0), (6.0, 7.0)], fill="white", color=INK, width=1.2, layer=2)
    c.circle((6.7, 1.45), 0.85, fill="#CFFAFE", color=GLASS, width=2.4, layer=2)
    c.polygon([(6.08, 1.7), (7.32, 1.7), (7.32, 5.6), (6.08, 5.6)], fill="#CFFAFE", color=None, layer=3)
    c.segment((6.7, 2.6), (6.7, 7.9), color=METAL, width=2.4, layer=4)
    c.segment((6.7, 2.6), (6.7, 4.0), color="#475569", width=4.5, layer=4)
    c.segment((7.8, 2.9), (7.8, 7.9), color=METAL, width=2.4, layer=4)
    c.segment((7.8, 2.9), (7.8, 4.0), color="#475569", width=4.5, layer=4)
    c.polygon([(8.08, 2.2), (8.32, 2.2), (8.32, 2.5), (8.08, 2.5)], fill="white", color=INK, width=1.0, layer=4)
    c.path([(6.7, 7.9), (6.7, 8.2), (10.2, 8.2)], color=INK, width=1.0)
    c.path([(7.8, 7.9), (7.8, 7.8), (10.2, 7.8)], color=INK, width=1.0)
    screen(c, 11.2, 8.0, "7.00", 2.0, 1.1)
    for (x, y), (u, v), t, side in (((5.86, 1.35), (4.4, 1.0), ["thin glass:", "here the voltage is made"], "left"), ((6.25, 3.0), (4.4, 2.6), ["liquid with a pH", "that stays the same"], "left"),
                                    ((6.65, 3.8), (4.4, 4.75), ["silver wire with", "silver chloride"], "left"), ((8.3, 2.35), (9.1, 1.9), ["small opening"], "right"),
                                    ((7.95, 3.6), (9.1, 3.3), ["second silver wire"], "right"), ((8.0, 5.3), (9.1, 5.3), ["strong salt solution"], "right")):
        c.segment((x, y), (u, v), color=GREY, width=0.8, layer=5)
        lines(c, u + (-0.12 if side == "left" else 0.12), v + 0.21 * (len(t) - 1), t, pos=side)
    words(c, 12.8, 0.6, "sample", ANALYTE, "left")

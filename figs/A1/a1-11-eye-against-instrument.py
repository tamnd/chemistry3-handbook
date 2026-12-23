"""A1, Chapter 11, fig:cal-eye-instrument. The least blue dye that an eye, a phone and a school instrument see."""

import math

from _a1_11 import ANALYTE, GREY, STRUT, TITRANT, page

from chb.figlib import FULL, figure

PHONE, TOOL, EYE = 0.020, 0.022, (0.005, 0.050)


@figure("a1-11-eye-against-instrument", size=(FULL, 1.65), aspect="auto", kind="graph",
        alt="A scale from 0.001 to 0.1 milligrams of blue dye per litre, on which each large step is ten times. The eye is a bar from 0.005 to 0.050. The phone is a dot at 0.020 and the instrument a dot at 0.022.")
def eye(c):
    page(c, FULL, 1.65)
    x = lambda v: 3.6 + 4.6 * (math.log10(v) + 3)
    c.segment((x(0.001), 0.95), (x(0.1), 0.95), color="ink", width=1.1)
    for k in range(-3, 0):
        for m in range(2, 10):
            if m * 10 ** k < 0.1:
                c.segment((x(m * 10 ** k), 0.95), (x(m * 10 ** k), 1.05), color="muted", width=0.7)
        c.segment((x(10 ** k), 0.9), (x(10 ** k), 3.9), color="light", width=0.8)
        c.segment((x(10 ** k), 0.85), (x(10 ** k), 1.1), color="ink", width=1.1)
        c.text((x(10 ** k), 0.55), {-3: "0.001", -2: "0.01", -1: "0.1"}[k])
    c.text(((x(0.001) + x(0.1)) / 2, 0.12), STRUT + "mg/L of a blue dye", color="mutedtext")
    for y, words in ((3.4, "the eye, 6 cm"), (2.5, "a phone, 6 cm"), (1.6, "an instrument, 1 cm")):
        c.text((0.0, y), STRUT + words, pos="right")
    c.segment((x(EYE[0]), 3.4), (x(EYE[1]), 3.4), color=TITRANT, width=7)
    c.circle((x(PHONE), 2.5), 0.14, n=20, fill=ANALYTE, color=ANALYTE)
    c.text((x(PHONE) + 0.3, 2.5), "0.020", pos="right", color=ANALYTE)
    c.circle((x(TOOL), 1.6), 0.14, n=20, fill=GREY, color=GREY)
    c.text((x(TOOL) + 0.3, 1.6), "0.022", pos="right", color=GREY)

"""A3, Chapter 11: summary wall meter scale."""

from _a3_11 import (
    ANALYTE,
    GLASS,
    INK,
    METAL,
    RIGHT,
    WRONG,
    ion,
    lines,
    other,
    page,
    screen,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-summary-wall-meter-scale", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Three boxes in a row with arrows. The wall, with a bulb of glass: a rival is counted too. The meter, with a box: a "
            "poor one loses a part of the voltage. The scale, with a line through two points: it is only tested between the "
            "buffers.")
def summary_wall_meter_scale(c):
    page(c, FULL, 2.8)
    for k, (t, rows, fix) in enumerate((("the wall compares", ["Its fault: a rival", "is added."], ["Found by a cup with the", "rival and without the ion"]),
                                   ("the meter listens", ["Its fault: it takes", "a part of the voltage."], ["Found by two buffers:", "the slope is too small"]),
                                   ("the scale translates", ["Its fault: nobody", "tested it outside."], ["Found by a third buffer", "beyond the cup"]))):
        x = 0.2 + 4.45 * k
        c.rounded_rect(x, 0.3, x + 4.15, 6.8, 0.15, color=METAL, width=0.9)
        words(c, x + 2.07, 6.4, t)
        lines(c, x + 2.07, 2.75, rows, WRONG)
        lines(c, x + 2.07, 1.4, fix, RIGHT)
        if k:
            c.arrow((x - 0.4, 4.7), (x + 0.3, 4.7), width=1.4)
    c.circle((2.27, 4.4), 0.62, fill=tint(GLASS, 0.75), color=GLASS, width=2.0)
    c.path([(1.95, 4.95), (1.95, 6.0)], color=INK, width=1.1)
    c.path([(2.59, 4.95), (2.59, 6.0)], color=INK, width=1.1)
    for p in ((1.2, 3.9), (1.3, 4.9), (3.3, 4.2)):
        ion(c, *p, 0.17)
    other(c, 3.25, 5.1, 0.17)
    screen(c, 6.72, 4.7, "177.5 mV", 2.5, 1.3)
    c.path([(9.9, 5.9), (9.9, 3.6), (12.6, 3.6)], color=INK, width=0.9)
    c.segment((10.1, 5.7), (12.4, 3.9), color=ANALYTE, width=1.6)
    for x in (10.6, 11.6):
        c.circle((x, 5.7 - (x - 10.1) * 1.8 / 2.3), 0.12, fill=ANALYTE, color=ANALYTE, width=0.8)

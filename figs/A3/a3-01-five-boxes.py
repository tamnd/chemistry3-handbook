"""A3, Chapter 1, fig:ins-five-boxes. The five boxes, and under them the parts of a colour meter."""

from _a3 import DISTURB, PART, STRUT, five, page, tint
from _a3_01 import cell, diode, lamp, screen
from chb.figlib import FULL, figure


@figure("a3-01-five-boxes", size=(FULL, 2.2), kind="drawing",
        alt="Five boxes in a row with arrows from left to right: source, sample, selector, detector, number. Under them stand the parts of a colour "
            "meter: a lamp, a cup with a blue liquid, a piece of coloured glass, a diode, and a screen with 0.41.")
def boxes(c):
    page(c, FULL, 2.2)
    at = five(c, 0.15, 13.3, 4.7, h=0.95)
    x = [at[p][0] for p in ("source", "sample", "selector", "detector", "number")]
    y = 2.45
    c.polygon([(x[0] + 0.4, y - 0.25), (x[2], y - 0.25), (x[2], y + 0.25), (x[0] + 0.4, y + 0.25)], fill="#FFF3BF", color="#FFF3BF", width=0.2)
    c.polygon([(x[2], y - 0.25), (x[3] - 0.12, y - 0.25), (x[3] - 0.12, y + 0.25), (x[2], y + 0.25)], fill="#FDD9B5", color="#FDD9B5", width=0.2)
    lamp(c, x[0], y, 0.4)
    cell(c, x[1] - 0.45, y - 0.9, 0.9, 1.8, fill="#8CBCEB")
    c.polygon([(x[2] - 0.12, y - 0.8), (x[2] + 0.12, y - 0.8), (x[2] + 0.12, y + 0.8), (x[2] - 0.12, y + 0.8)], fill=tint(DISTURB, 0.3), color=DISTURB, width=1.0)
    diode(c, x[3] - 0.1, y, h=1.1)
    c.path([(x[3] + 0.5, y + 0.2), (x[4] - 1.02, y + 0.2)], color=PART["detector"], width=1.0)
    c.path([(x[3] + 0.5, y - 0.2), (x[4] - 1.02, y - 0.2)], color=PART["detector"], width=1.0)
    screen(c, x[4], y, "0.41", w=2.0)
    for u, w in zip(x, ("lamp", "cup", "coloured glass", "diode", "converter and screen"), strict=True):
        c.text((min(u, 11.75), 0.9), STRUT + w, color="mutedtext")
    c.text((6.73, 0.3), STRUT + "a colour meter")

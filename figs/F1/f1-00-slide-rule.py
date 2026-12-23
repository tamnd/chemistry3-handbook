"""F1, Papers, fig:f1-slide-rule. Two strips with one logarithmic scale each, and a paper circle with degrees.

Both strips are in one drawing, so they have the same scale in print, on a screen and in a copy."""

import math

from _f1_00 import DECADE_MARKS

from chb.figlib import FULL, figure, tint

LONG = 12.0                                     # the length of a decade in the units of the drawing
BLUE, BROWN = "#4C7391", "#8A5A12"
ALT = ("Two paper strips and a paper circle. Each strip has the same scale from 1 to 10, with wide steps at the left and narrow "
       "ones at the right: one has its marks at the lower edge, the other at the upper edge. The circle has a mark for each five "
       "degrees and a number for each thirty degrees, counted against the clock from the right.")


def strip(c, y0, y1, up, color):
    """One strip between y0 and y1. With up=True the marks stand on the lower edge and point up."""
    c.polygon([(-0.35, y0), (LONG + 0.35, y0), (LONG + 0.35, y1), (-0.35, y1)], fill=tint(color, 0.9), color="ink", width=0.6)
    edge, way = (y0, 1) if up else (y1, -1)
    for m in [*DECADE_MARKS, 10.0]:
        x = LONG * math.log10(m)
        whole = abs(m - round(m)) < 1e-6
        half = abs(2 * m - round(2 * m)) < 1e-6
        c.segment((x, edge), (x, edge + way * (0.36 if whole else 0.26 if half else 0.18)), width=0.7 if whole else 0.4)
        if whole:
            c.label((x, edge + way * 0.62), f"{m:.0f}", pos="center", size="small", tick=True, gap=0)


@figure("f1-00-slide-rule", size=(FULL, 3.6), aspect="equal", kind="drawing", alt=ALT)
def cut(c):
    strip(c, 7.0, 8.0, True, BLUE)
    strip(c, 5.7, 6.7, False, BROWN)
    middle, r = (3.1, 2.55), 2.5
    c.circle(middle, r, color="ink", width=0.7, fill=tint(BLUE, 0.94))
    for deg in range(0, 360, 5):
        a = math.radians(deg)
        inner = r - (0.32 if deg % 30 == 0 else 0.22 if deg % 10 == 0 else 0.13)
        c.segment((middle[0] + r * math.cos(a), middle[1] + r * math.sin(a)),
                  (middle[0] + inner * math.cos(a), middle[1] + inner * math.sin(a)), width=0.6 if deg % 30 == 0 else 0.35)
        if deg % 30 == 0:
            c.label((middle[0] + (r - 0.68) * math.cos(a), middle[1] + (r - 0.68) * math.sin(a)), f"{deg}", pos="center",
                    size="small", tick=True, gap=0)
    c.segment((middle[0] - 1.35, middle[1]), (middle[0] + 1.35, middle[1]), color="muted", width=0.4)
    c.segment((middle[0], middle[1] - 1.35), (middle[0], middle[1] + 1.35), color="muted", width=0.4)
    c.point(middle, r=1.4)
    for k, words in enumerate(["The strips: cut along the outer lines.", "Lay the marks edge to edge, and slide.",
                               "", "The circle: cut it out, and draw", "an arrow from the middle.", "One turn is one period."]):
        if words:
            c.text((6.3, 4.1 - 0.55 * k), words, pos="right", gap=0)

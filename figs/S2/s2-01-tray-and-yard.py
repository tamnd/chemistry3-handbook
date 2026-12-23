"""S2, Chapter 1, fig:pud-tray-and-yard. A puddle on earth and a puddle on a plastic tray, both cut open: only the earth is wet inside."""

from _s2 import SKY, TRAY, TRAY_LINE, WATER, WATER_EDGE, Art, box, dense, number, page, pattern, spline, strip
from _s2_01 import grass, tag

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-tray-and-yard", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures, cut open. On the left a puddle stands on brown earth, and under the puddle a part of the earth is dark and wet. On the right "
            "the same water stands in a dark blue plastic tray on a table, and the wood under the tray is dry.")
def tray_and_yard(c):
    page(c, FULL, 3.0)
    b1, b2 = strip(c, 2, FULL, 3.0, top=None)
    x, y = b1[0], b1[1]
    a = Art(c)
    a.shape(box(*b1, 0.3), SKY, "#C9B99C", 1.0)
    earth = [(x, y + 3.7), (x + 1.3, y + 3.7), (x + 2.0, y + 3.3), (x + 4.6, y + 3.3), (x + 5.3, y + 3.7), (b1[2], y + 3.7), (b1[2], y + 0.3), (b1[2] - 0.09, y + 0.09), (b1[2] - 0.3, y), (x + 0.3, y), (x + 0.09, y + 0.09), (x, y + 0.3)]
    a.shape(earth, "#C79A63", "#7A4B22", 1.3)
    a.shape([(x + 1.3, y + 3.68), (x + 2.0, y + 3.3), (x + 4.6, y + 3.3), (x + 5.3, y + 3.68), *spline([(x + 5.45, y + 3.68), (x + 5.2, y + 2.6), (x + 4.4, y + 1.7), (x + 3.2, y + 1.5), (x + 2.1, y + 1.75), (x + 1.4, y + 2.6), (x + 1.15, y + 3.68)], closed=False)], "#7B5230", None)
    for p in ((0.7, 2.9), (1.0, 1.1), (5.7, 2.4), (5.4, 0.9), (3.1, 0.75), (0.6, 1.9), (6.0, 1.5), (2.2, 0.6)):
        a.shape(spline([(x + p[0] - 0.17, y + p[1]), (x + p[0], y + p[1] + 0.13), (x + p[0] + 0.18, y + p[1] + 0.02), (x + p[0], y + p[1] - 0.12)]), "#A9835A", "#7A4B22", 0.8)
    a.shape([(x + 1.52, y + 3.6), (x + 5.08, y + 3.6), (x + 4.6, y + 3.3), (x + 2.0, y + 3.3)], WATER, WATER_EDGE, 1.4)
    grass(a, (x + 0.35, x + 0.85, x + 5.85, x + 6.25), y + 3.72)
    number(c, (x + 0.5, b1[3] - 0.5), 1)
    tag(a, (x + 3.25, y + 5.9), "earth")
    x, y = b2[0], b2[1]
    wood = dense([(x + 0.5, y + 2.0), (x + 6.05, y + 2.0), (x + 6.05, y + 3.05), (x + 0.5, y + 3.05)])
    a.shape(wood, "#DDAE74", None)
    pattern(a, wood, "wood")
    a.c.path(wood, closed=True, color="#7A4B22", width=1.4)
    for k in (0.8, 5.3):
        a.shape(box(x + k, y + 0.15, x + k + 0.45, y + 2.0, 0.02), "#DDAE74", "#7A4B22", 1.3)
    a.shape([(x + 1.35, y + 3.72), (x + 5.2, y + 3.72), (x + 5.02, y + 3.3), (x + 1.53, y + 3.3)], WATER, WATER_EDGE, 1.2)
    a.shape([(x + 0.95, y + 4.05), (x + 1.2, y + 4.05), (x + 1.55, y + 3.28), (x + 5.0, y + 3.28), (x + 5.35, y + 4.05), (x + 5.6, y + 4.05), (x + 5.15, y + 3.08), (x + 1.4, y + 3.08)], TRAY, TRAY_LINE, 1.3)
    tag(a, (x + 3.25, y + 5.9), "plastic tray")

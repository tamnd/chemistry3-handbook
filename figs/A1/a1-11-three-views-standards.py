"""A1, Chapter 11, fig:cal-three-views. Three cells, the dye molecules in them, and the line."""

from _a1_04 import frame, places
from _a1_11 import A, A0, ANALYTE, B, C, STRUT, cell, dots, page, plot, yellow

from chb.figlib import FULL, figure

COLOURS = "real"
SHOW = ((2, 4), (6, 12), (10, 20))                           # mg/L and the molecules in the drawing: two for each mg/L
assert all(n == 2 * v for v, n in SHOW)


@figure("a1-11-three-views-standards", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three views. What you see: three cells, pale, middle and deep yellow, with 2, 6 and 10 milligrams per litre. What the particles do: three boxes of water with 4, 12 and 20 yellow "
            "dye molecules. What the symbols say: six points on a line that climbs from 0.001 to 0.501.")
def views(c):
    page(c, FULL, 2.75)
    y0, y1 = 0.55, 6.25
    frame(c, 0.1, y0, 3.0, y1, "What you see")
    frame(c, 3.25, y0, 7.95, y1, "What the particles do")
    frame(c, 8.2, y0, 13.36, y1, "What the symbols say")
    for k, (v, n) in enumerate(SHOW):
        y = 4.55 - 1.85 * k
        cell(c, 0.4, y, 0.95, 1.45, yellow(v))
        c.text((1.5, y + 0.65), STRUT + f"{v} mg/L", pos="right")
        c.polygon([(3.45, y - 0.05), (7.75, y - 0.05), (7.75, y + 1.5), (3.45, y + 1.5)], fill="#EFF6FB", color="light", width=0.6)
        for x, z in places(n, (3.7, y + 0.18, 7.5, y + 1.28), 0.42, 20 + k):
            c.circle((x, z), 0.13, n=20, fill="#F2C40F", color="#8A6A00", width=0.7)
    f = plot(c, (9.35, 1.85, 13.0, 5.4), (0, 10), (0, 0.55), (0, 5, 10), (0, 0.25, 0.5), "mg/L", "$A$")
    f.curve(lambda t: A0 + B * t, 0, 10, color="ink", width=1.2)
    dots(f, C, A)
    c.text((11.1, 0.85 - 0.02), "$A = A_0 + B\\,c$", color=ANALYTE)

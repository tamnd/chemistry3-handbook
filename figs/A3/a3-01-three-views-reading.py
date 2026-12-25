"""A3, Chapter 1, fig:ins-three-views. One reading: the cup before the lamp, the photons and the molecules, and the number."""

from _a3 import ANALYTE, STRUT, page
from _a3_01 import cell, lamp, panel, screen
from chb.figlib import FULL, figure

PANELS = ((0.1, 4.5, "What you see", "a blue drink before a lamp"), (4.75, 9.15, "What the particles do", "some photons are taken"),
          (9.4, 13.36, "What the symbols say", "a number without its story"))


@figure("a3-01-three-views-reading", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three views. What you see: a lamp shines through a cup with a blue drink. What the particles do: seven arrows of light enter from the "
            "left among blue dots, which are molecules of the dye. Three arrows end at a dot, and four come out on the right. What the symbols say: a "
            "screen with y = 0.24, and under it A = minus log T.")
def views(c):
    page(c, FULL, 2.55)
    for a, b, head, foot in PANELS:
        panel(c, a, b, 0.75, 5.75, head, foot)
    lamp(c, 1.0, 3.2, 0.36)
    c.polygon([(1.65, 2.75), (4.2, 2.75), (4.2, 3.65), (1.65, 3.65)], fill="#FFF7D6", color="#FFF7D6", width=0.2)
    cell(c, 2.2, 1.6, 1.4, 3.0, fill="#8CBCEB", level=0.8)
    c.polygon([(5.7, 1.1), (8.2, 1.1), (8.2, 5.4), (5.7, 5.4)], fill="#EFF6FD", color="#5B6472", width=0.8)
    molecules = ((6.3, 1.75), (7.5, 2.0), (6.7, 2.95), (7.75, 3.45), (6.15, 3.95), (7.3, 4.65), (6.5, 5.05), (7.9, 2.72))
    for p in molecules:
        c.circle(p, 0.17, n=28, fill=ANALYTE, color=ANALYTE, width=0.5)
    for y, stop in ((1.38, 0), (1.99, 7.33), (2.35, 0), (2.95, 6.53), (3.3, 0), (4.3, 0), (4.65, 7.13)):
        if stop:
            c.arrow((4.95, y), (stop, y), color="#A16207", width=1.2)
        else:
            c.arrow((4.95, y), (8.95, y), color="#A16207", width=1.2)
    screen(c, 11.38, 3.9, "$y = 0.24$", w=2.6, h=1.0)
    c.text((11.38, 2.3), r"$A = -\log_{10} T$")

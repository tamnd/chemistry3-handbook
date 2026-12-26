"""A3, Chapter 9, fig:clm-rolled. The strip becomes a tube with a detector at its end."""

from _a3_09 import EXTRA, FIRST, GREY, SECOND, STEEL, STREAM, box, field, grains, hills, page, pl, tint, tube, words
from chb.figlib import FULL, figure

H = 2.9


@figure("a3-09-strip-becomes-a-tube", size=(FULL, H), kind="drawing",
        alt="Left: a strip of paper with two spots and a front. An arrow leads to a tube full of grains with the same two spots as two bands. A lamp "
            "and a detector stand at the end of the tube, and a line with two hills comes out of them.")
def draw(c):
    page(c, FULL, H)
    field(c, 0.6, 1.4, 1.8, 6.3, "#FBFAF5")
    field(c, 0.6, 1.4, 1.8, 5.4, tint(STREAM, 0.86))
    c.polygon([(0.6, 1.4), (1.8, 1.4), (1.8, 6.3), (0.6, 6.3)], color="ink", width=0.9)
    c.segment((0.6, 2.1), (1.8, 2.1), color=GREY, width=0.9)
    c.segment((0.6, 5.4), (1.8, 5.4), color=GREY, width=0.9)
    for y, ink in ((3.2, FIRST), (4.7, SECOND)):
        c.circle((1.2, y), 0.22, fill=tint(ink, 0.3), color=ink, width=0.9)
    words(c, 1.95, 5.4, "front", "mutedtext", "right")
    words(c, 1.2, 0.8, "the strip")
    c.arrow((2.5, 3.8), (3.6, 3.8), color="ink", width=1.4)
    tube(c, 4.2, 10.0, 3.8, 1.1, fill=tint(STREAM, 0.88))
    grains(c, 4.4, 9.8, 3.27, 4.33, 0.14)
    for a, b, ink in ((6.0, 6.7, FIRST), (7.9, 8.6, SECOND)):
        c.polygon([(a, 3.27), (b, 3.27), (b, 4.33), (a, 4.33)], fill=tint(ink, 0.25), color=ink, width=0.9, opacity=0.65)
    c.arrow((3.75, 4.9), (4.95, 4.9), color=STREAM, width=1.2)
    words(c, 5.1, 4.9, "the liquid is pushed", STREAM, "right")
    words(c, 7.1, 2.6, "the tube with its powder")
    c.segment((10.0, 3.8), (10.95, 3.8), color=STEEL, width=2.2)
    box(c, 10.95, 3.2, 12.95, 4.4, EXTRA, 0.8, 1.2)
    words(c, 11.95, 3.8, "detector", EXTRA)
    c.arrow((11.95, 3.15), (11.95, 2.55), color="ink", width=1.1)
    f = pl.Frame(c, (0, 8), (0, 1.1), box=(10.3, 1.0, 13.2, 2.45))
    hills(c, f, (0, 8), [(3.0, 0.3, 0.9, 0, SECOND), (5.4, 0.45, 0.75, 0, FIRST)])
    words(c, 11.75, 0.55, "time", "mutedtext")

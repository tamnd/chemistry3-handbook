"""A3, Chapter 9, fig:clm-standard-inside. Two injections, and one ratio."""

from _a3_09 import FIRST, GREY, SECOND, hills, model, page, plot, spot, words
from chb.figlib import FULL, figure

H = 2.8


@figure("a3-09-standard-inside", size=(FULL, H), kind="graph",
        alt="Two traces, each with a blue peak and an ochre peak. In the first injection the areas are 500 and 400. In the second one, a tenth "
            "smaller, they are 450 and 360. The ratio is 1.25 in both.")
def draw(c):
    page(c, FULL, H)
    for k, (name, size) in enumerate((("full drop", 1.0), ("a tenth less", 0.9))):
        y = 4.3 - 2.95 * k
        f = plot(c, (2.6, y, 9.8, y + 2.1), (0, 8), (0, 1.35), range(0, 9), x="minutes" if k else "")
        hills(c, f, (0, 8), [(1.0, 0.05, 0.25, 0, GREY), (3.4, 0.09, 1.0 * size, 0, FIRST), (5.6, 0.12, 0.6 * size, 0, SECOND)])
        words(c, *spot(f, 3.6, 0.95), str(round(500 * size)), FIRST, "right")
        words(c, *spot(f, 5.9, 0.6), str(round(400 * size)), SECOND, "right")
        words(c, 0.3, y + 1.0, name, pos="right")
        words(c, 11.6, y + 1.0, f"{round(500 * size)} / {round(400 * size)} = 1.25")
    words(c, *spot(f, 3.4, 1.25), "analyte", FIRST)
    words(c, *spot(f, 5.6, 1.0), "standard", SECOND)
    model(c, 13.0, 6.75)

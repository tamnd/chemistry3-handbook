"""M3, Chapter 14, fig:las-slope-of-the-use. What is still to be paid for the part of new aluminium in three lives (ex:las-pay-back and the text after it)."""

from _m3_14 import (
    FULL,
    GREY,
    PULL,
    RIGHT,
    SCRAP,
    curve,
    figure,
    page,
    plot,
    says,
    words,
)

MORE = 5.9 * 134.6 - 292
PETROL = 0.35 * 0.041 * 34.2 * 10                          # MJ for 1000 km
CURRENT = 0.8 * 0.041 * 3.6 * 10
assert round(MORE / PETROL) == 102 and round(MORE / CURRENT) == 425


@figure("m3-14-slope-of-the-use", size=(FULL, 2.9), kind="graph",
        alt="What is still to be paid, in megajoules, against distance in thousands of kilometres. All three lines start at 502. With petrol the line falls through zero at 102 and goes on below it. In an electric car it falls to 266 at 200. In a shelf it stays at 502.")
def use(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.7, 1.3, 10.6, 6.3), (0, 200), (-500, 600), (0, 50, 100, 150, 200), (-500, 0, 500), "distance in 1000 km", "still to be paid, in MJ", ytick=lambda v: f"${v}$")
    c.segment(at(0, 0), at(200, 0), color=GREY, width=1.2, dash="dashed")
    curve(c, at, lambda d: MORE, 0, 200, colour=GREY, width=2.2)
    curve(c, at, lambda d: MORE - CURRENT * d, 0, 200, colour=SCRAP, width=2.2)
    curve(c, at, lambda d: MORE - PETROL * d, 0, 200, colour=PULL, width=2.2)
    p = at(MORE / PETROL, 0)
    c.circle(p, 0.13, color=PULL, width=1.6, fill="white")
    words(c, p[0] + 0.2, p[1] + 0.3, "paid", pos="right", gap=0, colour=PULL)
    words(c, 2.0, 2.0, ["below this line", "the part saves energy"], pos="right", gap=0, colour=RIGHT)
    for v, ink, lines in ((MORE, GREY, ["in a shelf"]), (MORE - CURRENT * 200, SCRAP, ["in an electric car"]), (MORE - PETROL * 200, PULL, ["in a car", "with petrol"])):
        words(c, 10.8, at(200, v)[1] + (0.4 if len(lines) > 1 else 0), lines, pos="right", gap=0, colour=ink)
    says(c, 13.2, 0.15, "model")

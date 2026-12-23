"""P3, Chapter 11, fig:osm-lab-sticks. Five cups of sugar water and five portions of carrot."""

from _p3_11 import SUGAR, SWEET, WATER, arrowhead, beaker, page, rect, tint, words

from chb.figlib import FULL, figure

CARROT, DARK = "#F08A24", "#8A4B08"


def stick(c, x, y, w, h):
    c.rounded_rect(x, y, x + w, y + h, min(w, h) * 0.3, color=DARK, width=0.8, fill=CARROT)


@figure("p3-11-lab-carrot-sticks", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="At the top one carrot, cut into sticks of the same thickness, in five portions of 10 grams. Below them five cups of 100 millilitres, marked 0, 50, 100, 150 and 200, the grams of sugar in a litre. In each cup lies one portion under the liquid.")
def sticks(c):
    page(c, FULL, 3.0)
    assert [round(g / 342.3, 3) for g in (50, 100, 150, 200)] == [0.146, 0.292, 0.438, 0.584]
    words(c, 6.7, 7.25, "one carrot, five portions of 10 g", DARK)
    for k, g in enumerate((0, 50, 100, 150, 200)):
        x = 1.6 + 2.55 * k
        for i in range(4):
            stick(c, x - 0.75, 5.75 + 0.27 * i, 1.5, 0.2)
        arrowhead(c, (x, 5.6), (x, 4.95), DARK, 1.2)
        y = beaker(c, x, 1.25, 2.0, 3.4, 0.8, tint(SUGAR, 0.9 - 0.0012 * g) if g else "#D5ECE9", SUGAR if g else WATER)
        for i in range(4):
            stick(c, x - 0.62 + 0.34 * i, 1.33, 0.2, 1.5)
        rect(c, x - 0.5, y - 0.72, x + 0.5, y - 0.17, "white", "ink", 0.7)
        words(c, x, y - 0.45, str(g))
        words(c, x, 0.85, f"{g // 10} g", SUGAR if g else WATER)
    words(c, 6.7, 0.35, "grams of sugar in each cup of 100 mL")
    assert SWEET

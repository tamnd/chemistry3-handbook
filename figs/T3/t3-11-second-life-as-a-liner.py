"""T3, Chapter 11, fig:fpr-liner. A thin bag that serves once more takes the place of a bin liner."""

from _t3 import GONE, GREY, MASS, arrow, cross, page, says, words
from _t3_11 import bag, rect

from chb.figlib import figure


def bin_(c, x, y, s=1.0):
    c.polygon([(x - 0.75 * s, y + 0.9 * s), (x + 0.75 * s, y + 0.9 * s), (x + 0.6 * s, y - 0.9 * s), (x - 0.6 * s, y - 0.9 * s)], fill=None, color=GREY, width=1.4)
    c.path([(x - 0.85 * s, y + 0.55 * s), (x - 0.7 * s, y + 0.98 * s), (x + 0.7 * s, y + 0.98 * s), (x + 0.85 * s, y + 0.55 * s)], color=MASS, width=1.8)


@figure("t3-11-second-life-as-a-liner", size=(5.3, 3.1), kind="drawing",
        alt="Two rows. Upper row, one life: a thin bag, 8.12 grams, goes to the kitchen and is thrown away, and a bin liner of 9.3 grams is bought too and thrown away. Lower row, two lives: the thin bag goes to the kitchen, then into the bin as a liner, and the liner of 9.3 grams is crossed out, because nobody has to make it.")
def fig(c):
    page(c, 5.3, 3.1)
    for y0, t in ((4.15, "one life"), (0.95, "two lives")):
        c.rounded_rect(0.2, y0, 13.25, y0 + 3.0, 0.15, color=GREY, width=0.8)
        words(c, 0.45, y0 + 2.6, t, pos="right", colour="mutedtext")
    y = 5.3
    bag(c, 2.4, y, 0.7)
    words(c, 2.4, y - 0.97, "8.12 g", size="footnotesize")
    arrow(c, [(3.3, y), (5.2, y)], "gone")
    words(c, 5.4, y, "thrown away", pos="right")
    rect(c, 8.6, y - 0.6, 9.5, y + 0.6, colour=MASS, fill=MASS, k=0.8)
    words(c, 9.05, y - 0.88, "9.3 g", size="footnotesize")
    words(c, 9.05, y + 0.95, "a liner is bought")
    arrow(c, [(9.8, y), (11.1, y)], "gone")
    bin_(c, 12.2, y, 0.75)
    y = 2.1
    bag(c, 2.4, y, 0.7)
    words(c, 2.4, y - 0.97, "8.12 g", size="footnotesize")
    arrow(c, [(3.3, y), (5.2, y)])
    bin_(c, 6.3, y, 0.8)
    words(c, 4.3, y + 0.35, "again")
    rect(c, 8.6, y - 0.6, 9.5, y + 0.6, colour=GONE, k=0.8)
    cross(c, 9.05, y, r=0.55)
    words(c, 9.8, y, ["This liner need", "not be made."], pos="right")
    says(c, 13.2, 0.35, "our drawing, masses from a report of 2011")

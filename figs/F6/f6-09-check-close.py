"""F6, Chapter 9, fig:crd-check-close. Three things that one can do with an empty place."""

from _f6_09 import GREY, SOURCE, box, card, empty, figure, page, say

WIDTH = 0.9 * 5.3


@figure("f6-09-check-close", size=(WIDTH, 1.62), aspect="auto", kind="story",
        alt="Three steps with arrows between them. 1, an empty box between silicon and tin. 2, the same box with the number 73. 3, a list: a metal of weight 72 and density 5.5, with a heavy white oxide and a "
            "chloride that boils near 90 degrees.")
def close(c):
    page(c, WIDTH, 1.62)
    for k, title in enumerate(("1. leave it empty", "2. say a number", "3. say what it is like")):
        x = 1.65 + 3.75 * k + (0.6 if k == 2 else 0)
        say(c, x, 3.95, title, color=GREY)
        if k < 2:
            card(c, x, 3.2, "Si", "28", h=0.85)
            empty(c, x, 2.05, "" if k == 0 else "73", h=0.95, color=GREY if k == 0 else SOURCE)
            card(c, x, 0.9, "Sn", "118", h=0.85)
            c.arrow((x + 0.95, 2.05), (x + 1.95 + 0.25 * k - 0.25, 2.05), color=GREY, width=1.3)
    x = 9.75
    box(c, x - 1.9, 0.45, x + 1.9, 3.65, SOURCE, "white", 1.2)
    for k, words in enumerate(("a metal, weight 72", "density 5.5", "a heavy oxide, 4.7", "its chloride boils", "at about 90 °C")):
        say(c, x - 1.65, 3.2 - 0.54 * k - (0.06 if k < 4 else 0), words, pos="right", color=SOURCE)

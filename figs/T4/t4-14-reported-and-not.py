"""T4, Chapter 14, fig:rtk-reported-and-not. What a public record of releases holds, and what is not in it."""

from _t4_14 import BACK, FULL, RIGHT, WRONG, cross, figure, hook, layer, page, tint, words

IN = ("substances on a list, by name", "tonnes in one year", "to the air, the water, the ground", "plants above a certain size", "what the plant says itself")
OUT = ("substances that are not on the list", "the worst hour of the year", "how much reached a person", "small plants, cars, farms, stoves", "how much lies in the tank")


@figure("t4-14-reported-and-not", size=(FULL, 2.5), kind="drawing",
        alt="Two lists. In the record: substances on a list, tonnes in one year, to the air, the water and the ground, plants above a certain size, what the plant says itself. Not in the record: substances that are not on the list, the worst hour of the year, how much reached a person, small plants, cars, farms and stoves, how much lies in the tank.")
def views(c):
    page(c, FULL, 2.5)
    for x, title, rows, col, mark in ((0.1, "In the record", IN, RIGHT, hook), (6.85, "Not in the record", OUT, WRONG, cross)):
        c.rounded_rect(x, 0.2, x + 6.55, 6.1, 0.15, color=col, width=1.2, fill=tint(col, 0.94), layer=BACK)
        words(c, x + 3.27, 5.6, title, colour=col)
        for i, t in enumerate(rows):
            mark(c, x + 0.5, 4.75 - 0.95 * i, 0.15)
            words(c, x + 0.85, 4.75 - 0.95 * i, t, pos="right")

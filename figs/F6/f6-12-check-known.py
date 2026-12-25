"""F6, Chapter 12, fig:brd-check-known. Three sentences and three drawers."""

from _f6_12 import FULL, GREY, WOOD, bold, box, figure, page, rect, say, tint


@figure("f6-12-check-known", size=(0.9 * FULL, 1.7), aspect="auto", kind="drawing",
        alt="Left, three slips of paper: a, the attack was on 22 April 1915; b, 5000 men died on that evening; c, Haber belonged to the staff of the unit. Right, a chest with three drawers: known, reported by one side, invented later.")
def known(c):
    page(c, 0.9 * FULL, 1.7)
    for k, words in enumerate((["(a) the attack was", "on 22 April 1915"], ["(b) 5000 men died", "on that evening"], ["(c) Haber belonged to", "the staff of the unit"])):
        y = 3.62 - 1.42 * k
        box(c, 0.1, y - 0.55, 4.5, y + 0.55, GREY, "white", 0.9)
        say(c, 0.35, y + 0.21, words, pos="right", size="small", lead=0.44)
        c.path([(4.6, y), (4.95, 2.2 + 0.2 * (y - 2.2))], color=GREY, width=1.2, dash="dashed")
    say(c, 5.3, 2.2, "?", color=GREY, size="large")
    rect(c, 5.9, 0.05, 12.0, 4.27, WOOD, tint(WOOD, 0.5), 1.3)
    for k, words in enumerate(("known", "reported by one side", "invented later")):
        y = 3.52 - 1.36 * k
        rect(c, 6.15, y - 0.58, 11.75, y + 0.58, WOOD, tint(WOOD, 0.86), 1.1)
        say(c, 8.95, y + 0.18, bold(words), size="small")
        c.circle((8.95, y - 0.3), 0.1, n=24, color=WOOD, fill=WOOD, width=0.6)

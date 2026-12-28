"""E3, Chapter 8. Red things of two families."""

from _e3_08 import BEET, FULL, INK, RED, figure, page, panel, swatch, tint, words


@figure("e3-08-two-red-families", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two panels. On the left the anthocyanins: strawberry, cherry, red cabbage, red radish, rose. On the right the "
             "betalains: beetroot, chard, cactus fruit, amaranth, bougainvillea.")
def two_red_families(c):
    page(c, FULL, 2.7)
    for x0, x1, name, color, things in ((0.3, 6.4, "anthocyanins", RED, ("strawberry", "cherry", "red cabbage", "red radish", "rose")),
                                        (7.05, 13.15, "betalains", BEET, ("beetroot", "chard", "cactus fruit", "amaranth", "bougainvillea"))):
        panel(c, x0, 0.25, x1, 6.0)
        words(c, (x0 + x1) / 2, 6.4, name, color=color)
        for k, thing in enumerate(things):
            y = 5.3 - 1.07 * k
            swatch(c, x0 + 1.2, y, {"red cabbage": "#8B2C6B", "chard": "#C2185B", "bougainvillea": "#C2208F", "amaranth": "#9B1B4B"}.get(thing, color), 0.9, 0.55)
            words(c, x0 + 2.1, y, thing, pos="right")

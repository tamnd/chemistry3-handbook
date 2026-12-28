"""E3, Chapter 9, fig:nos-check-menu. Six words from a menu."""

from _e3_09 import FULL, GREY, INK, figure, page, panel, words


@figure("e3-09-check-taste-or-smell", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="Six cards with the words sour, vanilla, salty, smoky, hot from chilli, and strawberry.")
def menu(c):
    page(c, FULL, 1.45)
    for k, t in enumerate(("sour", "vanilla", "salty", "smoky", "hot (chilli)", "strawberry")):
        x, y = 2.35 + 4.38 * (k % 3), 2.7 - 1.65 * (k // 3)
        panel(c, x - 2.0, y - 0.62, x + 2.0, y + 0.62, GREY, 0.94)
        words(c, x, y, t, color=INK)

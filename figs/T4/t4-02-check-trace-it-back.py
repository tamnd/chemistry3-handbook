"""T4, Chapter 2, fig:fed-check-trace-it-back. Three things with the words that stand on them, and ten letters to choose from."""

from _t4_02 import FULL, box, can, figure, page, shirt, tumbler, words


@figure("t4-02-check-trace-it-back", size=(FULL, 2.5), kind="drawing",
        alt="A drinking glass with the words sand, soda, limestone. A shirt with the label 60 percent cotton and 40 percent polyester. A can of a fizzy drink with the list water, sugar, carbon dioxide.")
def views(c):
    page(c, FULL, 2.5)
    for k, (title, lines) in enumerate((("1: a glass", ["melted from", "sand, soda, limestone"]), ("2: a shirt", ["60 \\% cotton", "40 \\% polyester"]), ("3: a fizzy drink", ["water, sugar,", "carbon dioxide"]))):
        x = 0.2 + 4.5 * k
        box(c, x, 0.3, x + 4.2, 5.5)
        words(c, x + 2.1, 5.9, title)
        words(c, x + 2.1, 1.05, lines)
    tumbler(c, 2.3, 2.1, 2.3)
    shirt(c, 6.8, 2.0, 2.6)
    can(c, 11.3, 2.0, 2.5, "#B91C1C")

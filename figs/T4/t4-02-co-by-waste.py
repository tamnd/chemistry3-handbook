"""T4, Chapter 2, fig:fed-co-by-waste. A co-product, a by-product and a waste beside each other."""

from _t4_02 import FULL, RIGHT, WRONG, band, box, figure, page, unit, words


@figure("t4-02-co-by-waste", size=(FULL, 2.9), kind="drawing",
        alt="Three plants. The first makes phenol and propanone from the same reaction, and both are sold. The second makes a product and, in a side reaction, a little of something else that is sold too. The third "
            "makes a product and a stream that nobody buys.")
def views(c):
    page(c, FULL, 2.9)
    for k, (title, a, wa, b, wb, colour, low) in enumerate((
            ("co-product", "phenol", 0.62, "propanone", 0.4, RIGHT, ["one reaction gives both", "in a fixed ratio"]),
            ("by-product", "product", 0.75, "a little B", 0.16, "#A16207", ["a side reaction gives it,", "a buyer takes it"]),
            ("waste", "product", 0.75, "no buyer", 0.16, WRONG, ["it costs money", "to be rid of it"]))):
        x = 0.15 + 4.5 * k
        box(c, x, 1.55, x + 4.28, 6.25)
        words(c, x + 2.14, 6.7, title)
        unit(c, x + 0.7, 3.95, "plant", w=1.0, h=1.7)
        band(c, (x + 1.2, 4.35), (x + 2.35, 5.2), wa)
        band(c, (x + 1.2, 3.6), (x + 2.35, 2.7), wb, colour=colour, k=0.3)
        words(c, x + 2.45, 5.2, a, pos="right")
        words(c, x + 2.45, 2.7, b, pos="right", colour=colour)
        words(c, x + 2.14, 0.85, low, colour="mutedtext")

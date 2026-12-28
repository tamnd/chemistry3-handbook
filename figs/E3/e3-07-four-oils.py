"""E3, Chapter 7, fig:oil-four-oils. The linoleic and the linolenic acid in four fats, in grams for 100 g."""

from _e3_07 import FAT, FULL, RAD, figure, graph, oil, page, tint, words


@figure("e3-07-four-oils", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four horizontal bars. Butter has 1.8 g of linoleic and 1.2 g of linolenic acid in 100 g. Olive oil has 9.8 and 0.8, "
            "sunflower oil 65.7 and none, linseed oil 15.6 and 53.5.")
def four_oils(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 75), (0, 4), (2.6, 1.3, 13.0, 5.5), [0, 10, 20, 30, 40, 50, 60, 70], [], "grams in 100 g of the fat")
    for k, (name, two, three) in enumerate((("butter", 1.83, 1.18), ("olive oil", 9.76, 0.76), ("sunflower oil", 65.7, 0.0), ("linseed oil", 15.6, 53.5))):
        y0, y1 = 3.2 - k, 3.8 - k
        a, b, e = f.P((0, y0)), f.P((two, y1)), f.P((two + three, y1))
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(FAT, 0.45), color=FAT, width=0.9)
        if three:
            c.polygon([(b[0], a[1]), (e[0], a[1]), e, b], fill=tint(RAD, 0.35), color=RAD, width=0.9)
        words(c, 2.45, (a[1] + b[1]) / 2, name, pos="left")
    for x, color, name in ((4.2, FAT, "two double bonds"), (8.6, RAD, "three double bonds")):
        c.polygon([(x, 5.95), (x + 0.45, 5.95), (x + 0.45, 6.25), (x, 6.25)], fill=tint(color, 0.45 if color == FAT else 0.35), color=color, width=0.9)
        words(c, x + 0.6, 6.1, name, pos="right")

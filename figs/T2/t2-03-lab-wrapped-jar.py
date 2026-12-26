"""T2, Chapter 3, fig:cdc-lab-wrapped-jar. The two runs with cups in socks, on a tray."""

from _t2_03 import FULL, GREY, WATER, beside, cup, figure, page, thermometer, words

COLOURS = "real"


@figure("t2-03-lab-wrapped-jar", size=(FULL, 2.9), kind="apparatus",
        alt="Two trays with two cups each. Run 1: cup A is bare and cup B wears two socks. Run 2: cup C wears one sock and cup D wears four. A loose sheet of paper lies on each "
            "cup, and a thermometer stands beside each tray.")
def views(c):
    page(c, FULL, 2.9)
    for x, title, pair in ((0.6, "run 1", (("A", 0, "bare"), ("B", 2, "two socks"))), (7.3, "run 2", (("C", 1, "one sock"), ("D", 4, "four socks")))):
        words(c, x + 2.85, 6.95, title)
        c.path([(x, 2.0), (x + 0.15, 1.75), (x + 5.55, 1.75), (x + 5.7, 2.0)], color=GREY, width=2.0)
        for i, (name, socks, word) in enumerate(pair):
            a = x + 0.75 + 2.75 * i
            cup(c, a, 1.8, 1.4, 3.1, WATER, socks)
            words(c, a + 0.7, 2.9, name)
            words(c, a + 0.7, 1.2, word)
            words(c, a + 0.7, 5.75, "paper" if i == 0 else "", colour="mutedtext")
    words(c, 0.6, 0.35, "250 g of warm water in each cup, at most 45 °C, with an adult", pos="right", colour="mutedtext")

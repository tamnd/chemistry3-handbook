"""S14, Chapter 11, fig:gia-price-list. A pencil, a lump of graphite and rough diamonds, with two prices."""

from _s14_11 import STRUT, page

from chb.figlib import FULL, figure, photo


@figure("s14-11-price-list-of-carbon", size=(FULL, 2.05), kind="photograph",
        alt="Three photographs side by side: the tip of a pencil, with the words its lead: graphite and clay; a shiny grey lump of graphite, 0.1 cent for one gram; "
            "five small rough diamonds, yellow and clear, 33 dollars for one gram.")
def price_list(c):
    page(c, FULL, 2.05)
    for x, w, name, first, second in ((0.0, 4.1, photo.read("photos/pencil-hb"), "the lead of a pencil", "graphite and clay"),
                                      (5.1, 2.72, photo.read("photos/graphite-new-hampshire"), "graphite", "1 g costs 0.1 cent"),
                                      (9.0, 4.1, photo.read("photos/diamonds-rough"), "diamonds for saws", "1 g costs 33 dollars")):
        photo.show(c, name, width=w, at=(x, 5.2), bar=False, credit=False)
        c.text((x + w / 2, 1.35), STRUT + first)
        c.text((x + w / 2, 0.85), STRUT + second, color="mutedtext")

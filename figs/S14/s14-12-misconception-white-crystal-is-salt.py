"""S14, Chapter 12, fig:des-misconception-white-crystal-is-salt. Five white crystals and three structures behind them."""

from _s14_12 import COLOUR, badge, page

from chb.figlib import FULL, figure

FIVE = (("snow", "molecular", "small molecules"), ("sugar", "molecular", "small molecules"), ("table salt", "ionic", "ions"), ("Epsom salt", "ionic", "ions and water"),
        ("quartz", "giant", "one net"))


@figure("s14-12-misconception-white-crystal-is-salt", size=(FULL, 1.6), kind="drawing",
        alt="Five small white crystals that look alike. Their names are snow, sugar, table salt, Epsom salt and quartz. Under them stand the signs of their structures: molecules twice, ions twice "
            "and one giant net.")
def white(c):
    page(c, FULL, 1.6)
    for k, (name, kind, word) in enumerate(FIVE):
        x, y, s, d = 1.4 + 2.67 * k, 2.65, 0.5, 0.26
        c.path([(x - s, y), (x + s - d, y), (x + s - d, y + 0.75), (x - s, y + 0.75)], closed=True, color="#4B5563", width=0.9, fill="#F8FAFC")
        c.path([(x - s, y + 0.75), (x - s + d, y + 0.75 + d), (x + s, y + 0.75 + d), (x + s - d, y + 0.75)], closed=True, color="#4B5563", width=0.9, fill="white")
        c.path([(x + s - d, y), (x + s, y + d), (x + s, y + 0.75 + d), (x + s - d, y + 0.75)], closed=True, color="#4B5563", width=0.9, fill="#E5E7EB")
        c.text((x, 2.15), r"\strut " + name, pos="center")
        badge(c, x, 1.35, kind)
        c.text((x, 0.75), r"\strut " + word, pos="center", size="footnotesize", color=COLOUR[kind])

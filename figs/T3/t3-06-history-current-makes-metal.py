"""T3, Chapter 6, fig:nrj-history-current-makes-metal. Aluminium in 1884, 1886 and 2024."""

from _t3 import FILL, GREY, MAIN, MARK, MASS, WATER, page, tint, words
from _t3_06 import person, rect
from chb.figlib import FULL, figure


@figure("t3-06-history-current-makes-metal", size=(FULL, 2.8), kind="story",
        alt="Three pictures. In 1884 a balance is level, with an ounce of silver on one side and an ounce of aluminium on the "
            "other, both at 1.10 dollars. In 1886 three people stand beside each other: Charles Hall and Julia Hall in Ohio, and "
            "Paul Héroult in France, with a pot and two wires. In 2024 a roll of metal has the price of less than 3 dollars for a "
            "kilogram.")
def views(c):
    page(c, FULL, 2.8)
    for x, t in ((2.2, "1884"), (6.73, "1886"), (11.4, "2024")):
        c.text((x, 6.6), r"\textbf{" + t + "}")
    for x in (4.3, 9.4):
        c.segment((x, 0.4), (x, 6.6), color="light", width=0.8)
    c.segment((2.2, 1.9), (2.2, 5.1), color="ink", width=1.8)
    c.segment((1.4, 1.9), (3.0, 1.9), color="ink", width=2.2)
    c.segment((0.9, 5.0), (3.5, 5.0), color="ink", width=1.8)
    for x, ink in ((0.95, GREY), (3.45, MASS)):
        c.segment((x, 5.0), (x - 0.55, 3.4), color="ink", width=0.8)
        c.segment((x, 5.0), (x + 0.55, 3.4), color="ink", width=0.8)
        c.path([(x - 0.65, 3.4), (x - 0.35, 3.15), (x + 0.35, 3.15), (x + 0.65, 3.4)], color="ink", width=1.3, closed=True)
        c.polygon([(x - 0.35, 3.45), (x + 0.35, 3.45), (x + 0.22, 3.8), (x - 0.22, 3.8)], fill=tint(ink, 0.45), color=ink, width=0.9)
    words(c, 0.95, 2.7, "silver")
    words(c, 3.3, 2.7, "aluminium")
    words(c, 2.2, 1.1, ["1.10 dollars", "for each ounce"])
    for x in (5.05, 6.05, 8.55):
        person(c, x, 2.6, 2.4)
    words(c, 5.55, 1.7, ["Charles and", "Julia Hall", "Ohio"])
    words(c, 8.55, 1.7, ["Paul", "Héroult", "France"])
    rect(c, 6.75, 2.6, 7.95, 3.5, "ink", "#F59E0B", 0.5, 1.4)
    for x in (7.05, 7.65):
        c.segment((x, 2.95), (x, 4.6), color="ink", width=2.4, layer=MARK)
    c.path([(7.05, 4.6), (7.05, 5.2)], color=WATER, width=1.4)
    c.path([(7.65, 4.6), (7.65, 5.2)], color=WATER, width=1.4)
    words(c, 7.35, 5.55, "current", colour=WATER)
    for r in (1.05, 0.85, 0.65, 0.45):
        c.circle((11.4, 3.7), r, fill=tint(MASS, 0.7) if r > 1 else None, color=MASS, width=1.0, layer=FILL if r > 1 else MAIN)
    c.path([(11.4, 2.65), (13.0, 2.65)], color=MASS, width=2.0)
    words(c, 11.4, 1.1, ["less than 3 dollars", "for a kilogram"])

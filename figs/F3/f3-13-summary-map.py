"""F3, Chapter 13, fig:con-summary-map. The way of the Avogadro constant from a measurement to a definition, and what is left for the reader."""

from _f3_13 import DOUBT, FIXED, OTHER, READ, tint

from chb.figlib import FULL, figure


@figure("f3-13-summary-map", size=(FULL, 2.9), kind="drawing",
        alt="A map in four steps from left to right. Two roads, balls and balances, lead to seven values that do not quite agree. Votes and wider bars join them to one "
            "number. A vote of a conference makes it exact. Below it an arrow leads to the cylinder of the kilogram, which took over the doubt. The last box is your own result, "
            "with the volume, the pressure and the temperature as lines and a line of zero for the constant.")
def summary_map(c):
    def box(x, y, w, h, lines, colour):
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(colour, 0.85), color=colour, width=0.9)
        for k, words in enumerate(lines):
            c.text((x + w / 2, y + h / 2 + 0.25 * (len(lines) - 1) - 0.5 * k), words, pos="center")

    box(0, 4.3, 2.5, 1.2, ["balls:", "count atoms"], READ)
    box(0, 2.3, 2.5, 1.2, ["balances:", "weigh with light"], OTHER)
    box(3.6, 3.1, 2.7, 1.6, ["seven values,", "1.9 times too", "far apart"], DOUBT)
    box(7.3, 3.1, 2.5, 1.6, ["one number", "with votes and", "wider bars"], DOUBT)
    box(10.8, 3.1, 2.4, 1.6, ["fixed by vote:", "exact"], FIXED)
    c.arrow((2.55, 4.8), (3.55, 4.3), width=0.9)
    c.arrow((2.55, 2.95), (3.55, 3.5), width=0.9)
    c.arrow((6.35, 3.9), (7.25, 3.9), width=0.9)
    c.arrow((9.85, 3.9), (10.75, 3.9), width=0.9)
    box(6.6, 0.3, 3.2, 1.2, ["the doubt goes to", "the old kilogram"], DOUBT)
    c.arrow((10.9, 3.05), (9.6, 1.55), width=0.9, color=DOUBT)
    box(10.4, 0.3, 2.8, 1.2, ["your budget:", "a line of zero"], READ)
    c.arrow((12.0, 3.05), (12.0, 1.55), width=0.9)
    box(0, 0.3, 5.4, 1.2, ["ask each bar: who made it,", "and what did they expect?"], FIXED)

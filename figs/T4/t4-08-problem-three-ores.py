"""T4, Chapter 8: what is in 100 kg of three ores, and their prices"""

from _t4_08 import GREY, IRON_INK, page, says, tint, TITAN_INK, words

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-08-problem-three-ores", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three bars that lie, each for 100 kilograms of ore. Rutile: 95 titanium dioxide, 1 iron oxide, 4 other; 1310 dollars a tonne. Slag: 85, 10 and 5; 990 dollars. Ilmenite: 52.6 and 47.4; 500 dollars.")
def f(c):
    page(c, FULL, H)
    s = 0.085
    words(c, 2.1, 6.0, r"$\mathrm{TiO_2}$", pos="right", colour=TITAN_INK)
    words(c, 10.5, 6.0, "$\\mathrm{FeO}$", pos="left", colour=IRON_INK)
    words(c, 13.3, 6.0, "price of a tonne", pos="left", colour=GREY)
    for y, name, white, iron, price in ((4.8, "rutile", 95, 1, 1310), (3.4, "slag", 85, 10, 990), (2.0, "ilmenite", 52.6, 47.4, 500)):
        rest, x = 100 - white - iron, 2.0
        words(c, 1.85, y, name, pos="left")
        for much, ink, k in ((white, TITAN_INK, 0.7), (rest, GREY, 0.85), (iron, IRON_INK, 0.45)):
            if much > 0.01:
                c.polygon([(x, y - 0.45), (x + s * much, y - 0.45), (x + s * much, y + 0.45), (x, y + 0.45)], fill=tint(ink, k), color=ink, width=0.9)
                if much > 8:
                    words(c, x + s * much / 2, y, f"{much:g} kg")
                x += s * much
        words(c, 13.3, y, f"{price} \\$", pos="left")
    words(c, 10.65, 4.8, "1 kg", pos="right", colour=IRON_INK)
    says(c, 13.3, 0.4, "our round numbers for the iron of slag and rutile")

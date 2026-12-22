"""F2, Chapter 1, fig:rsk-one-gram-of-steam. One gram of water and its steam at 100 degrees Celsius, on one scale with a carton of milk."""

from _f2_01 import HOT, WATER, tint, words

from chb.figlib import FULL, figure

LITRES = 1.0 / 18.015 * 0.0831446 * 373.15 / 1.01325          # one gram of steam as an ideal gas
EDGE = (1000 * LITRES) ** (1 / 3)
assert round(LITRES, 1) == 1.7 and round(1000 * LITRES, -2) == 1700 and round(EDGE, 1) == 11.9


def block(c, x, y, a, h, colour):
    s = 0.34 * a
    c.polygon([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], fill=tint(colour, 0.8), width=0.9)
    c.polygon([(x, y + h), (x + s, y + h + s), (x + a + s, y + h + s), (x + a, y + h)], fill=tint(colour, 0.92), width=0.9)
    c.polygon([(x + a, y), (x + a + s, y + s), (x + a + s, y + h + s), (x + a, y + h)], fill=tint(colour, 0.65), width=0.9)


@figure("f2-01-one-gram-of-steam", size=(FULL, 2.5), kind="graph",
        alt="Three bodies on one scale. A cube of water with an edge of 1 centimetre, 1 gram. A cube of steam with an edge of 11.9 centimetres, 1.7 litres, also "
            "1 gram. A carton of milk of 1 litre, 7 centimetres wide and 20.4 centimetres high, for comparison.")
def one_gram(c):
    c.view(-2, 52, -4.8, 23.4)
    block(c, 2.5, 0, 1.0, 1.0, WATER)
    block(c, 15, 0, EDGE, EDGE, HOT)
    block(c, 40, 0, 7.0, 20.4, "muted")
    c.arrow((5.5, 0.7), (13.5, 0.7), width=1.4)
    words(c, 9.4, 2.2, "it boils", size="small")
    for x, lines in ((3.2, ("water, 1 g", "1 mL")), (22, ("steam, 1 g", "1.7 L")), (44.5, ("a carton of milk", "1 L"))):
        words(c, x, -1.6, lines, size="small", step=1.75)

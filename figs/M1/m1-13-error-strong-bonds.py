"""M1, Chapter 13, fig:hrd-error-strong-bonds. Cup, bag and band: the same bonds, and what is different."""

from _m1_13 import CRYSTAL, HOT, bag, chain, cup, loop, page, tangle, words

from chb.figlib import FULL, figure


@figure("m1-13-error-strong-bonds", size=(FULL, 2.7), kind="drawing",
        alt="A table with the columns cup, bag and band. Bonds along the chain: single bonds of carbon three times. Can pieces of the chain move at 20 degrees Celsius? No, in the tangle, yes. What holds the piece together? "
            "The stopped tangle, crystals, ties.")
def bonds(c):
    page(c, FULL, 2.7)
    x = (6.4, 9.2, 12.0)
    for p, t in zip(x, ("cup", "bag", "band"), strict=True):
        words(c, p, 4.6, t)
    cup(c, x[0], 5.05, 1.1)
    bag(c, x[1], 5.05, 0.8, 0.32, wide=0.95)
    loop(c, x[2], 5.5, 0.75, 0.28)
    rows = ((3.65, ["bonds along the chain"], ("C–C", "C–C", "C–C"), "ink"), (2.4, ["can pieces of the chain", "move at 20 °C?"], ("no", "in the tangle", "yes"), HOT),
            (1.0, ["what holds the piece", "together?"], ("a stopped tangle", "crystals", "ties"), CRYSTAL))
    for y, name, cells, colour in rows:
        c.segment((0.2, y + 0.62), (13.4, y + 0.62), color="light", width=0.7)
        for k, t in enumerate(name):
            words(c, 0.3, y + 0.42 * ((len(name) - 1) / 2 - k), t, pos="right")
        for p, t in zip(x, cells, strict=True):
            words(c, p, y, t, colour)

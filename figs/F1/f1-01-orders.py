"""F1, Chapter 1, fig:uni-orders. The unit of a rate constant for the orders 0 to 3."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

ROWS = [(0, "mol/(L s)", "1"), (1, "1/s", "mol/L"), (2, "L/(mol s)", "mol²/L²"), (3, "L²/(mol² s)", "mol³/L³")]


@figure("f1-01-orders", size=(FULL, 2.45), kind="drawing",
        alt="Four rows for the orders 0, 1, 2 and 3. In each row the rate has mol per litre and second. The constant k has mol per litre and "
            "second, one per second, litre per mole and second, and litre squared per mole squared and second. The power of the "
            "concentration has 1, mol per litre, mol squared per litre squared, and mol cubed per litre cubed.")
def orders(c):
    c.fixed = 1.0
    heads = ((0.6, "order $m$"), (3.6, "rate $r$"), (7.4, "constant $k$"), (11.5, "$c^m$"))
    for x, name in heads:
        c.text((x, 3.65), name, pos="center")
    for i, (m, k, power) in enumerate(ROWS):
        y = 2.85 - 0.95 * i
        c.text((0.6, y), str(m), pos="center")
        for x, words, colour in ((3.6, "mol/(L s)", NUMBER), (7.4, k, UNIT), (11.5, power, WHOLE)):
            c.polygon([(x - 1.45, y - 0.36), (x + 1.45, y - 0.36), (x + 1.45, y + 0.36), (x - 1.45, y + 0.36)], fill=tint(colour, 0.86), color="none", width=0)
            c.text((x, y), words, pos="center", color=colour)
        c.text((5.5, y), "$=$", pos="center")
        c.text((9.45, y), r"$\times$", pos="center")

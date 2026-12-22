"""F1, Chapter 1, fig:uni-chain. The rate constant of NO and O3 from the unit of the air to the unit of the flask."""

from _f1_01 import NA, NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure

assert round(1.8e-14 * NA / 1000 / 1e7, 1) == 1.1


def fraction(c, x, y, top, low, w, colour=UNIT):
    c.text((x, y + 0.4), top, pos="center", color=colour)
    c.segment((x - w, y), (x + w, y), color="ink", width=0.9)
    c.text((x, y - 0.42), low, pos="center", color=colour)


def strike(c, x, y, half, colour):
    c.segment((x - half, y - 0.16), (x + half, y + 0.16), color=colour, width=1.5)


@figure("f1-01-chain", size=(FULL, 1.6), kind="drawing",
        alt="1.8 times ten to the minus 14 cubic centimetres per molecule and second, times 6.022 times ten to the 23 molecules per mole, times "
            "1 litre per 1000 cubic centimetres. The molecules are struck out in green, the cubic centimetres in blue. The result is 1.1 "
            "times ten to the 7 litres per mole and second.")
def chain(c):
    c.fixed = 1.0
    y = 1.65
    c.text((0, y), r"$1.8\times10^{-14}$", pos="right", gap=0, color=NUMBER)
    fraction(c, 2.95, y, "cm³", "molecule s", 0.95)
    c.text((4.22, y), r"$\times$", pos="center")
    fraction(c, 6.2, y, r"$6.022\times10^{23}$ molecules", "1 mol", 1.65)
    c.text((8.15, y), r"$\times$", pos="center")
    fraction(c, 9.25, y, "1 L", "1000 cm³", 0.8)
    c.text((10.35, y), "$=$", pos="center")
    c.text((10.6, y), r"$1.1\times10^{7}$", pos="right", gap=0, color=NUMBER)
    fraction(c, 12.85, y, "L", "mol s", 0.5)
    strike(c, 2.95, y + 0.42, 0.35, NUMBER)
    strike(c, 9.6, y - 0.4, 0.35, NUMBER)
    strike(c, 2.8, y - 0.42, 0.75, WHOLE)
    strike(c, 7.15, y + 0.4, 0.75, WHOLE)
    c.text((0, 0), "green: molecules leave", pos="right", gap=0, color=WHOLE)
    c.text((4.9, 0), "blue: cubic centimetres leave", pos="right", gap=0, color=NUMBER)

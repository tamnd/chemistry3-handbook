"""A3, Chapter 11: volts or amperes."""

from _a3_11 import ion, page, table
from chb.figlib import FULL, figure


@figure("a3-11-volts-or-amperes", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A table. A sensor of voltage compares two sides, takes nearly nothing, covers many powers of ten, turns 1 millivolt "
            "into 4 percent, has no zero, and is disturbed by a rival ion. A sensor of current counts what arrives, uses up a "
            "little, has a line over two or three powers of ten, turns 1 percent into 1 percent, has a zero, and is disturbed by "
            "still water and dirt on its film.")
def volts_or_amperes(c):
    page(c, FULL, 2.9)
    table(c, 0.4, 7.0, [3.0, 4.7, 4.9], [["", "sensor of voltage", "sensor of current"], ["what it does", "compares two sides", "counts what arrives"], ["what it takes", "nearly nothing", "a little of the substance"], ["its scale", "a logarithm", "a line, in its lower part"],
          ["a small error", "1 mV is 4 % of the amount", "1 % is 1 % of the amount"], ["its zero", "none", "a small current"], ["its enemy", "a rival ion", "still water, dirt on the film"], ["an example", "pH, calcium, fluoride", "oxygen, sugar"]], row=0.8)

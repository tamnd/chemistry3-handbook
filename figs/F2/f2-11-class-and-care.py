"""F2, Chapter 11, fig:air-care. A table of the four classes, their codes, and how a store keeps them, after Annexes I and IV of Regulation (EC) No 1272/2008."""

from _f2_11 import GOOD, HOT, OIL, WATER, table

from chb.figlib import FULL, figure

ROWS = [("lights itself in air", "H250", "any air, even a little", ("closed, under a gas", "that does nothing")),
        ("reacts with water", ("H260, H261", "EUH014"), ("water, a damp hand,", "damp air"), ("dry and closed, under a gas", "that does nothing")),
        ("heats itself", "H251, H252", "a large, warm heap", ("cool, in small amounts,", "with air between them")),
        ("may form peroxides", "EUH019", ("air and light,", "for months"), ("dark, closed, with the date of", "opening; never kept long"))]


@figure("f2-11-class-and-care", size=(FULL, 2.45), kind="graph",
        alt="A table with four rows. Lights itself in air, H250: trouble starts with any air; closed, under a gas that does nothing. Reacts with water, H260, H261, EUH014: with water, a damp hand or damp air; "
            "dry and closed. Heats itself, H251, H252: with a large, warm heap; cool, in small amounts, with air between them. May form peroxides, EUH019: with air and light for months; dark, "
            "closed, with the date of opening.")
def care(c):
    c.view(0, 14.0, 0, 6.45)
    table(c, (0.5, 4.0, 6.2, 9.4), ("the class", "the code", "trouble starts with", "so the store keeps it"), ROWS, 14.0, 6.4, step=1.38, marks=(0.22, (HOT, WATER, OIL, GOOD)))

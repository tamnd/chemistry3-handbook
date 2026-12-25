"""I2, Chapter 6, fig:spn-list. Eleven rows of a table of 1929 for iron sulfate, without water and with seven."""

from _i2_06 import MAGNETS
from chb.figlib import WIDE, figure, photo

COLOURS = "real"


@figure("i2-06-list-of-1929", size=(WIDE, 1.92), aspect="equal", kind="photograph",
        alt="A piece of a printed table. For FeSO4 seven rows: minus 258.7 degrees, 335; minus 253.0, 402; minus 195.8, 200.4; minus 103.5, 107.2; 17.1, 67.6; 19, 74.2; 642, 24.0. For FeSO4 with 7 H2O four rows: "
            "minus 259.17, 757; minus 252.77, 555; minus 195.65, 154.5; 16.5, 41.5.")
def list_of_1929(c):
    assert [x for _, x in MAGNETS["FeSO4.7H2O"][3]] == [757, 555, 154.5, 41.5]
    photo.show(c, photo.read("photos/critical-tables-1929-p357"), 10.6, bar=False, credit=False)

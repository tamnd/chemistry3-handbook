"""A2, Chapter 14, fig:cld-case-sheet. The first case with all four witnesses. The numbers are those of the record (chemotion.csv, first case)."""

from _a2 import page
from _a2_14 import full

from chb.figlib import FULL, figure

H = 3.6


@figure("a2-14-case-sheet", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="The sheet of the first case. Mass: peaks at 166 and 124. Infrared: a wide band at 3357 and strong bands at 1725 and 1604. Carbon: nine lines"
            " at 170.3, 156.5, 151.3, 140.8, 114.4, 114.1, 106.4, 21.5 and 21.3 ppm. Proton: signals at 6.47, 6.36, 5.65, 2.28 and 2.27 ppm; the comb at "
            "6.36 has steps of 1.7 Hz.")
def case_sheet(c):
    page(c, FULL, H)
    full(c, "first", H)

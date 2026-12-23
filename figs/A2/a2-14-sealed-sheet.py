"""A2, Chapter 14, fig:cld-sealed. The sealed case with all four witnesses. The numbers are those of the record (chemotion.csv, sealed case)."""

from _a2 import page
from _a2_14 import full

from chb.figlib import FULL, figure

H = 3.6


@figure("a2-14-sealed-sheet", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="The sheet of the sealed case. Mass: peaks at 236, 194, 152 and 137. Infrared: no wide band above 3100, strong bands at 1765 and 1684. "
            "Carbon: eleven lines at 196.4, 169.1, 168.4, 154.1, 150.2, 131.5, 128.2, 119.2, 117.5, 29.5 and 21.2 ppm. Proton: 7.84, 7.09, 6.95, 2.53, "
            "2.33 and 2.29 ppm, with combs of 8.6 and 2.1 Hz.")
def sealed_sheet(c):
    page(c, FULL, H)
    full(c, "sealed", H)

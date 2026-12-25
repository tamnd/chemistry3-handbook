"""T2, Chapter 1, fig:stw-slice-balance. The thin slice of T2 with molecules: what goes in, what goes out, and what stays."""

from _t2 import MOLECULES, slice_, words
from _t2_01 import math, page

from chb.figlib import FULL, figure

SAG = [(k / 20, 0.12 + 0.88 * math.exp(-2.2 * k / 20)) for k in range(21)]


@figure("t2-01-slice-balance", size=(FULL, 2.7), kind="drawing",
        alt="A layer of water with a thin slice in the middle. An arrow of green dots goes in on the left and another one goes out on "
            "the right. Above stands a curve of concentration that falls and gets flatter. The slice has the thickness delta x.")
def views(c):
    page(c, FULL, 2.7)
    slice_(c, 3.6, 0.95, 6.4, 5.1, "molecules", profile=SAG, axis="concentration", stays="stays")
    words(c, 3.4, 2.0, ["much", "goes in"], pos="left", colour=MOLECULES)
    words(c, 10.2, 2.0, ["less", "goes out"], pos="right", colour=MOLECULES)
    words(c, 3.4, 5.1, ["steep:", "large flux"], pos="left")
    words(c, 10.2, 4.1, ["gentle:", "small flux"], pos="right")

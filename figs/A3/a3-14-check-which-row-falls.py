"""A3, Chapter 14: check which row falls."""

from _a3_14 import cross, page, table
from chb.figlib import FULL, figure


@figure("a3-14-check-which-row-falls", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table with eight rows and three questions. The question that asks for a molecule crosses out flame, X-ray "
            "fluorescence and electrode. The question if it must be dissolved or fly crosses out coloured light, flame, gas column, "
            "liquid column and electrode. The question if heat would destroy it crosses out flame and gas column. Infrared light "
            "and Raman light have no cross.")
def check_which_row_falls(c):
    page(c, FULL, 2.6)
    names = ("coloured light", "flame", "X-ray fluorescence", "infrared light", "Raman light", "gas column", "liquid column", "electrode")
    y = table(c, 0.2, 6.3, (4.0, 2.9, 3.2, 2.9), [["", ["does it see only", "atoms or ions?"], ["must the crumb be", "dissolved or fly?"], ["does it need", "strong heat?"]], *[[t, "", "", ""] for t in names]], row=0.6)
    for j, out in enumerate(((1, 2, 7), (0, 1, 5, 6, 7), (1, 5))):
        for k in out:
            cross(c, (5.65, 8.7, 11.75)[j], y[k + 1], 0.16)

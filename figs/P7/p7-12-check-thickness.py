"""P7, Chapter 12, fig:pou-check-thickness. Four walls and their current densities."""

from _p7 import page
from _p7_12 import thickness
from _p7_14 import words

from chb.figlib import figure

W = 4.77
WALLS = (("P", "a tin", 0.2, 0.1), ("Q", "a tank", 5, 10), ("R", "a plate of a ship", 12, 8), ("S", "a sheet", 0.8, 1))
assert [n for n, _, mm, j in WALLS if thickness(j, years=10) / 1000 < mm / 10] == ["P", "R"]


@figure("p7-12-check-thickness", size=(W, 2.3), kind="map",
        alt="A table of four walls of iron. P, a tin, 0.2 millimetres, 0.1 microamperes for a square centimetre. Q, a tank, 5 millimetres, 10. R, a plate of a ship, 12 millimetres, 8. S, a "
            "sheet, 0.8 millimetres, 1.")
def walls(c):
    page(c, W, 2.3)
    words(c, (0.3, 1.3, 5.3, 8.4), ("", "The wall", "Thickness", "Current density"), [(n, t, f"{mm:g} mm", f"{j:g} µA/cm²") for n, t, mm, j in WALLS], 5.25, 1.05, 11.8)

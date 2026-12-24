"""S15, Chapter 5, fig:pct-check-share. Three slips with the elements of table salt, and one of them is right."""

from _s15 import page
from _s15_05 import slip, slip_of

from chb.figlib import FULL, figure

SALT = slip_of({"Na": 1, "Cl": 1})
assert SALT == [("Na", "39.3"), ("Cl", "60.7")]


@figure("s15-05-check-share", size=(FULL, 0.7), kind="drawing",
        alt="Three slips. Left: Na 50.0, Cl 50.0 percent. Middle: Na 39.3, Cl 60.7 percent. Right: Na 60.7, Cl 39.3 percent.")
def f(c):
    page(c, FULL, 0.7)
    for x, rows in zip((2.3, 6.67, 11.0), ([("Na", "50.0"), ("Cl", "50.0")], SALT, [("Na", "60.7"), ("Cl", "39.3")]), strict=True):
        slip(c, x, 1.6, rows, w=2.8)

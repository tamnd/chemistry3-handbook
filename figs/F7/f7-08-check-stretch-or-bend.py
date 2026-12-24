"""F7, Chapter 8, fig:wig-stretch-or-bend. The two places of methane in the row T2, for the check."""

from _f7 import page, row
from _f7_08 import DARK, MEASURED, ruler

from chb.figlib import FULL, figure


@figure("f7-08-check-stretch-or-bend", size=(FULL, 1.5), kind="graph",
        alt="A ruler of wavenumbers from 1000 to 3500 with two equal marks at 1306 and at 3019. Both have the name T2.")
def two(c):
    page(c, FULL, 1.5)
    x = ruler(c, 1000, 3500, 0.9, 12.5, 1.35, 500)
    for v in MEASURED["methane"]["T2"]:
        c.segment((x(v), 1.37), (x(v), 2.35), color=DARK, width=3.2)
        c.label((x(v) - 0.55, 2.85), str(v), pos="center")
        c.label((x(v) + 0.45, 2.85), row("T2"), pos="center")
    c.label((6.7, 0.35), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")

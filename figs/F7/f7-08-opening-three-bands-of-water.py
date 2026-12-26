"""F7, Chapter 8, fig:wig-opening. The light that came through water vapour, with three dark places."""

from _f7 import page
from _f7_08 import MEASURED, ruler, square

from chb.figlib import FULL, figure


@figure("f7-08-opening-three-bands-of-water", size=(FULL, 2.0), kind="graph",
        alt="A ruler of wavenumbers from 1000 to 4000. Over it lies a pale yellow band of light with three dark lines. They have the numbers 1595, 3657 and 3756. The last two lines are close together.")
def opening(c):
    page(c, FULL, 2.0)
    x = ruler(c, 1000, 4000, 0.9, 12.5, 1.35, 500)
    square(c, (x(1000), 1.6), (x(4000), 3.5), color="#A16207", fill="#FEF3C7", width=0.8)
    c.text((x(2600), 2.55), "light that came through", size="small", color="mutedtext")
    for v in sorted(v for bands in MEASURED["water"].values() for v in bands):
        c.segment((x(v), 1.62), (x(v), 3.48), color="ink", width=3.0)
        c.segment((x(v), 3.55), (x(v), 3.85), color="muted", width=0.8)
        c.label((x(v) + {3657: -0.45, 3756: 0.45}.get(v, 0), 4.15), str(v), pos="center")
    c.label((x(2500), 0.4), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")

"""F7, Chapter 8, fig:wig-patterns. The three vibrations of water with their places and rows."""

from _f7 import page, row
from _f7_08 import MEASURED, MODES, STRETCH, pattern

from chb.figlib import FULL, figure


@figure("f7-08-patterns-of-water", size=(FULL, 2.2), kind="drawing",
        alt="Three molecules of water with arrows. At 1595, row A1, the hydrogen atoms go down and toward each other and the oxygen atom goes up a little: the angle closes. At 3657, row A1, both hydrogen atoms go toward the oxygen atom along their bonds. At 3756, row B2, one bond gets longer and the other one shorter, and the oxygen atom goes sideways a little.")
def three(c):
    page(c, FULL, 2.2)
    places = sorted((v, r) for r, bands in MEASURED["water"].items() for v in bands)
    for k, (v, r) in enumerate(places):
        x = 2.4 + 4.35 * k
        assert MODES["water"][k].row == r
        pattern(c, "water", k, (x, 3.95), 1.45, 1.05, size=1.3, width=2.0)
        c.label((x - 0.75, 0.75), str(v), pos="center")
        c.label((x + 0.75, 0.75), row(r), pos="center", color=STRETCH)

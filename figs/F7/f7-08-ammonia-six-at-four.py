"""F7, Chapter 8, fig:wig-six-at-four. The six patterns of ammonia over the ruler of the measured places."""

from _f7 import page, row
from _f7_08 import MODES, STRETCH, band, pattern, ruler

from chb.figlib import FULL, figure

GROUPS = ((950, "A1", (0,), (1.2,), "bend"), (1627, "E", (1, 2), (3.75, 5.85), "bend"), (3337, "A1", (3,), (8.3,), "stretch"), (3444, "E", (4, 5), (10.45, 12.35), "stretch"))


@figure("f7-08-ammonia-six-at-four", size=(FULL, 2.7), kind="drawing",
        alt="Six molecules of ammonia with arrows over a ruler of wavenumbers from 500 to 4000. At 950 there is one pattern of the row A1: the umbrella opens and closes. At 1627 there are two patterns of the row E. At 3337 there is one of the row A1, all three bonds longer. At 3444 there are two of the row E.")
def six(c):
    page(c, FULL, 2.7)
    x = ruler(c, 500, 4000, 0.7, 12.7, 0.75, 500)
    for v, r, ks, xs, kind in GROUPS:
        band(c, x(v), 0.75, kind, 0.7)
        mid = sum(xs) / len(xs)
        c.segment((x(v), 1.5), (mid, 2.45), color="muted", width=0.8)
        if len(xs) > 1:
            c.segment((xs[0] - 0.75, 2.45), (xs[1] + 0.75, 2.45), color=STRETCH, width=1.3)
        c.label((mid, 6.2), str(v), pos="center")
        c.label((mid, 2.8), row(r), pos="center", color=STRETCH)
        for k, at in zip(ks, xs, strict=True):
            assert MODES["ammonia"][k].row == r and abs(MODES["ammonia"][k].place / v - 1) < 0.02
            pattern(c, "ammonia", k, (at, 4.75), 0.85, 0.6, turn=18, tilt=48, look="side", size=0.85)

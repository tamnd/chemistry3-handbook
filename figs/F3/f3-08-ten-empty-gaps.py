"""F3, Chapter 8, fig:two-ten-empty-gaps. Ten gaps of the rod where there should be none, and the globe."""

from _f3_08 import EMPTY_T, GAP, GLOBE_T, OTHER, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f3-08-ten-empty-gaps", size=(FULL, 1.45), aspect="auto", kind="graph",
        alt="An axis from 0 to 24 uncertainties, with a grey zone from 0 to 2. Ten dots for the rod lie between 0.2 and 2.4, most "
            "of them in the grey zone. One dot for the globe lies far to the right at 22.")
def ten_empty_gaps(c):
    f = ph.Frame(c, (-0.5, 24.5), (0, 4))
    c.polygon([f(0, 0), f(2, 0), f(2, 3), f(0, 3)], fill=tint("muted", 0.75), color=tint("muted", 0.75), width=0.2)
    c.path([f(0, 0), f(24, 0)], width=0.8)
    for t in range(0, 25, 2):
        c.tick(f(t, 0))
        c.text(f(t, 0), f"{t}", pos="below", gap=3)
    c.text(f(12, -1.7), "gap divided by its uncertainty", pos="center")
    last = {}
    for t in EMPTY_T:
        k = 0
        while k in last and t - last[k] < 0.27:
            k += 1
        last[k] = t
        c.point(f(t, 0.5 + 0.75 * k), color=OTHER, r=2.2)
    c.text(f(2.9, 1.2), "ten gaps inside one metal", pos="right", gap=0, color=OTHER)
    c.point(f(GLOBE_T, 0.5), color=GAP, r=2.8)
    c.text(f(GLOBE_T, 1.7), "nitrogen", pos="center", color=GAP)

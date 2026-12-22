"""P1, Chapter 8, fig:pul-sizes-to-scale. A disc for each main group atom of the first four periods."""

from _p1_08 import CLOUD, RADIUS

from chb.figlib import FULL, figure, tint
from chb.figlib.ptable import group, period


@figure("p1-08-sizes-to-scale", size=(FULL, 3.2), kind="periodic-table",
        alt="The first four rows of the periodic table without the groups 3 to 12. Each atom is a disc with its covalent "
            "radius to scale. In each row the discs shrink from left to right, and in each column they grow downward. "
            "Potassium is the largest and helium the smallest.")
def sizes(c):
    for s, r in RADIUS.items():
        if period(s) > 4:
            continue
        g = group(s)
        x, y = (g if g < 3 else g - 9.55) * 1.55, -1.52 * period(s) - (0.25 if period(s) == 4 else 0)
        c.circle((x, y), r / 260, fill=tint(CLOUD, 0.45), color="ink", width=0.6)
        small = period(s) == 1
        c.label((x + (r / 260 if small else 0), y), rf"\mathrm{{{s}}}", pos="right" if small else "center", size="footnotesize", tick=True)
        c.label((x, y - r / 260), str(r), pos="below", size="footnotesize", tick=True, color="muted", gap=1.5)
    assert max(RADIUS, key=lambda s: RADIUS[s] * (period(s) < 5)) == "K"

"""F1, Chapter 9, fig:eig-fermi-pair. The stretch and the double step of the bend of CO2, and the two measured lines (nistco2vib2026)."""

from _f1_09 import FIRST, KEEP, OTHER, SECOND
from _f1_09b import LINES, OTHER_LEVEL, STRETCH

from chb.figlib import WIDE, figure


@figure("f1-09-fermi-pair", size=(WIDE, 2.3), kind="drawing",
        alt="A diagram of levels. Left: the stretch at 1333. Right: the double step of the bend at 1340.55. In the middle the two measured "
            "lines at 1285.40 and 1388.15 per centimetre, far below and far above both.")
def fermi_pair(c):
    def y(v):
        return (v - sum(LINES) / 2) / 33
    for x, v, k, a, b in ((0, STRETCH, FIRST, "the stretch", "1333"), (6.6, OTHER_LEVEL, SECOND, "two steps of the bend", "1340.55")):
        c.path([(x, y(v)), (x + 1.6, y(v))], color=k, width=2.4)
        c.text((x + 0.8, y(v) - 0.35), b, pos="center", gap=0, color=k)
        c.text((x + (0.8 if x == 0 else 0.35), y(v) + 0.35), a, pos="center" if x == 0 else "right", gap=0, color=k)
        for w in LINES:
            c.path([(1.6 if x == 0 else 6.6, y(v)), (3.3 if x == 0 else 4.9, y(w))], color="muted", width=0.7, dash="dotted")
    for w, k, s in zip(LINES, (KEEP, OTHER), (-1, 1), strict=True):
        c.path([(3.3, y(w)), (4.9, y(w))], color=k, width=2.4)
        c.text((4.1, y(w) + 0.33 * s), f"{w:.2f}", pos="center", gap=0, color=k)
    c.text((4.1, 0), "measured", pos="center", gap=0, color="muted")
    c.view(-0.4, 10.2, -2.1, 2.1)

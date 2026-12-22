"""P2, Chapter 1, fig:eqp-scripps-missing. The carbon dioxide that each fuel makes with the oxygen that is gone, and what stayed."""

from _p2_01 import CO2 as BLUE
from _p2_01_air import CO2, LAST, O2, PETROL

from chb.figlib import FILL, FULL, figure, tint

GONE, STAYED = -float(O2[LAST][0]), float(CO2[LAST][0])
ROWS = (("carbon, 1", 1.0), ("petrol, 1.56", PETROL), ("methane, 2", 2.0))
MADE = [GONE / r for _, r in ROWS]
assert [round(m, 1) for m in MADE] == [118.2, 75.7, 59.1] and [round(m - STAYED, 1) for m in MADE] == [63.5, 21.0, 4.4]
ALT = ("Three bars for the carbon dioxide that 118 ppm of oxygen make. With carbon it is 118.2 ppm, with petrol 75.7 and with methane 59.1. "
       "In each bar the first 54.7 ppm are full, because they stayed in the air. The rest, 63.5, 21.0 or 4.4 ppm, is empty with a dashed edge.")


@figure("p2-01-scripps-missing", size=(FULL, 1.9), aspect="auto", alt=ALT, kind="graph")
def scripps_missing(c):
    for k, ((name, _), made) in enumerate(zip(ROWS, MADE, strict=True)):
        y = -10 * k
        c.polygon([(0, y), (STAYED, y), (STAYED, y + 6), (0, y + 6)], fill=tint(BLUE, 0.75), color=BLUE, layer=FILL)
        c.polygon([(STAYED, y), (made, y), (made, y + 6), (STAYED, y + 6)], fill="none", color=BLUE, dash="dashed")
        c.text((0, y + 3), name, pos="left", gap=6)
        c.text((made, y + 3), f"{made:.1f} ppm made, {made - STAYED:.1f} missing", pos="right", gap=6)
    c.text((STAYED / 2, 3), "54.7 ppm in the air", pos="center")

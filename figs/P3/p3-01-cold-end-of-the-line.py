"""P3, Chapter 1, fig:zer-cold-end. The pressure of 0.04 mol/L of nitrogen in a closed bulb down to 63 K, from data/P3/gas-thermometer."""

from _p3 import STRUT
from _p3_01 import PRESSURES, rows

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

COOL = [(r["T_K"], r["p_bar"], r["vapour_mol_L"]) for r in rows("data/P3/gas-thermometer/extract/nitrogen-cold.csv")]
P3, P4 = next((r["p_273_bar"], r["p_373_bar"]) for r in rows(PRESSURES) if r["gas"] == "nitrogen" and r["density_mol_L"] == 0.04)
SLOPE = (P4 - P3) / (373.124 - 273.16)
a, b = next((a, b) for a, b in zip(COOL, COOL[1:], strict=False) if a[2] <= 0.04 < b[2])
part = (0.04 - a[2]) / (b[2] - a[2])
DEW = (a[0] + part * (b[0] - a[0]), a[1] + part * (b[1] - a[1]))
assert round(DEW[0]) == 66 and abs(SLOPE - 0.0033) < 0.00005


@figure("p3-01-cold-end-of-the-line", size=(WIDE + 0.2, 2.7), kind="graph", aspect="auto",
        alt="The pressure in a closed bulb of nitrogen against the temperature from 0 to 150 kelvin. From 150 kelvin the pressure falls along a straight line to 0.22 bar at 66 kelvin. There the "
            "nitrogen begins to condense, and the pressure drops steeply to 0.125 bar at 63 kelvin, where the liquid freezes. A dashed line goes on straight to zero pressure at zero kelvin.")
def cold_end(c):
    ph.plot_frame(c, 0, 150, 0, 0.5, x="T", xunit="K", y="p", yunit="bar", xticks=(0, 50, 100, 150), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5))
    c.path([(0, 0), DEW], color="muted", width=0.9, dash="dashed")
    c.path([DEW, (148, DEW[1] + (148 - DEW[0]) * (P3 - DEW[1]) / (273.16 - DEW[0]))], color="accent", width=1.4)
    c.path([(t, p) for t, p, v in COOL if v < 0.04] + [DEW], color="accent", width=1.4)
    c.point(DEW, color="accent", r=2.6)
    c.point((0, 0), color="ink", hollow=True, r=3.0)
    c.text((DEW[0] + 3, DEW[1] - 0.02), STRUT + "66 K: it begins to condense", pos="right", gap=0)
    c.text((66, 0.13), STRUT + "part of it is liquid", pos="right", gap=0, color="mutedtext")
    c.text((97, 0.385), STRUT + "all of it is gas", pos="left", gap=0, color="accent")
    c.text((40, 0.175), STRUT + "only a line", pos="left", gap=0, color="mutedtext")

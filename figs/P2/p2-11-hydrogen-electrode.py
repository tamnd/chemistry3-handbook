"""P2, Chapter 11, fig:ele-hydrogen-electrode. The zero of the scale, and copper measured against it."""

from _p2_11 import BLUE, COPPER, liquid, plate
from _p2_11_cell import LEFT, RIGHT, TOP, WIDE_B, beakers, bridge
from _p2_11_table import E0

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

assert E0["H"] == 0 and f"{E0['Cu']:.2f}" == "0.34"


@figure("p2-11-hydrogen-electrode", size=(FULL, 3.5), kind="apparatus",
        alt="Two beakers with a salt bridge. In the left one a glass tube brings hydrogen gas to a sheet of platinum "
            "that stands half in acid and half in the gas; bubbles leave the tube. In the right one a copper strip stands in a blue "
            "solution. A voltmeter between the platinum and the copper shows 0.34 volt.")
def hydrogen_electrode(c):
    beakers(c, ("muted", BLUE))
    bridge(c)
    xr = RIGHT + WIDE_B - 0.55
    plate(c, xr - 0.5, 0.35, xr, 3.6, COPPER)
    # the hydrogen electrode: a tube with a foot, the platinum sheet on its wire
    x0, x1 = LEFT + 0.6, LEFT + 1.9
    c.path([(x0, 0.45), (x0, 3.75), (x1, 3.75), (x1, 0.45)], color=None, fill="white", layer=BACK)
    c.path([(x0, 0.45), (x0, 3.75), (x1, 3.75), (x1, 0.45)], width=0.9)
    liquid(c, x0, 0.45, x1, 1.4, "muted", 0.93)
    m = (x0 + x1) / 2
    plate(c, m - 0.34, 0.75, m + 0.34, 2.0, "#8A8F98")
    c.segment((m, 2.0), (m, TOP), width=0.9)
    c.path([(x0, 3.35), (LEFT - 1.1, 3.35)], width=0.9)
    c.path([(x0, 3.05), (LEFT - 1.1, 3.05)], width=0.9)
    c.arrow((LEFT - 1.9, 3.2), (LEFT - 0.6, 3.2), width=1.0)
    c.label((LEFT - 1.55, 3.6), ch.tex("H2"), pos="center")
    for x, y, r in ((0.76, 0.62, 0.07), (0.8, 1.0, 0.09), (1.74, 0.8, 0.08), (2.08, 0.5, 0.07), (0.42, 0.6, 0.07),
                    (2.12, 1.15, 0.09), (2.06, 1.8, 0.1), (0.4, 1.5, 0.09), (0.44, 2.15, 0.1)):
        c.circle((LEFT + x, y), r, width=0.5, fill="white")
    # the meter
    mid = (LEFT + RIGHT + WIDE_B) / 2
    pl.wire(c, [(m, TOP), (mid - 0.95, TOP)])
    pl.wire(c, [(mid + 0.95, TOP), (xr - 0.25, TOP), (xr - 0.25, 3.6)])
    c.rounded_rect(mid - 0.95, TOP - 0.4, mid + 0.95, TOP + 0.4, 0.12, width=0.9, fill="white")
    c.text((mid, TOP), "+0.34 V")
    c.text((LEFT + WIDE_B / 2, -0.4), "acid, H$^+$ 1 mol/L")
    c.text((RIGHT + WIDE_B / 2, -0.4), "Cu$^{2+}$ 1 mol/L")
    c.text((LEFT - 0.35, 1.35), "platinum", pos="left", gap=0)
    c.segment((LEFT - 0.3, 1.35), (m - 0.34, 1.35), color="muted", width=0.5)
    c.text((RIGHT + WIDE_B + 0.25, 1.35), "copper", pos="right", gap=0)

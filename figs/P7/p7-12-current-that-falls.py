"""P7, Chapter 12, fig:pou-current-that-falls. An invented metal with a skin, and a measured stainless steel."""

import math

from _p7 import page
from _p7_12 import OXIDIZED, current, nose, rows, say

from chb.figlib import FULL, figure

SHIFT = 0.197                                              # V, silver chloride in saturated potassium chloride against SHE
CURVE = [(float(r["E_V_vs_AgAgCl"]) + SHIFT, float(r["j_uA_cm2"])) for r in rows("skin-316l", "curve-c14")]


@figure("p7-12-current-that-falls", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of current density on a scale of powers of ten against potential. Left, invented: a rise to 10, a steep fall to 0.1 and a flat part. Right, measured on stainless steel: "
            "from 0.01 at 0.35 volts a slow rise to about 3 at 1.1 volts and then a jump over 40.")
def falls(c):
    page(c, FULL, 2.9)
    f = current(c, (1.6, 1.2, 6.5, 6.5), xr=(-0.7, 0.5), yr=(-2, 2), xt=(-0.6, -0.2, 0.2), yt=(-2, -1, 0, 1, 2))
    f.curve(c, nose, -0.7, 0.5, color=OXIDIZED, width=1.9)
    say(c, f.at(-0.5, 60), "invented", pos="right", gap=0, color="mutedtext")
    say(c, f.at(-0.59, 0.035), "active", pos="right", gap=3)
    say(c, f.at(0.12, 0.12), "passive", pos="above", gap=3)
    g = current(c, (8.2, 1.2, 13.1, 6.5), xr=(0.2, 1.4), yr=(-2, 2), xt=(0.2, 0.6, 1.0, 1.4), yt=(-2, -1, 0, 1, 2), names=False)
    pts = [g.at(e, j) for e, j in CURVE if j >= 0.01]
    c.path(pts, color="ink", width=1.7)
    c.segment(g.at(0.2, 10), g.at(1.4, 10), width=0.8, dash="dashed", color="muted")
    say(c, g.at(0.24, 60), "measured", pos="right", gap=0, color="mutedtext")
    say(c, g.at(0.24, 10), "the limit, 10", pos="below right", gap=2)
    assert abs(math.log10(min(j for e, j in CURVE if e > 0.45)) + 1.8) < 0.1

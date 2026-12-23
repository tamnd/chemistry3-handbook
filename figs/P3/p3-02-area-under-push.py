"""P3, Chapter 2, fig:acc-area-under-push. Four stairs of the outer pressure with equal ratios, below the curve of 300 K."""

import numpy as np
from _p3 import STRUT, WORK, tint
from _p3_02 import COOL, litres, slow_work, stairs

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

N = 4
PRESSURES = [3 * (1 / 3) ** (k / N) for k in range(N + 1)]
KJ, MOST = stairs(300, PRESSURES) / 1000, slow_work(300, 3, 1) / 1000
assert (round(KJ, 2), round(MOST, 2)) == (2.40, 2.74)


@figure("p3-02-area-under-push", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="Pressure against volume from 8.3 to 24.9 litres. The curve of 300 kelvin falls from 3 bar to 1 bar. Four stairs lie below the curve. The area below the stairs is 2.40 kilojoules, and the area below the curve is 2.74.")
def under_push(c):
    ph.plot_frame(c, 4, 28, 0, 3.4, x="V", xunit="L", y="p_{\\mathrm{ext}}", yunit="bar", xticks=(5, 10, 15, 20, 25), yticks=(0, 1, 2, 3))
    v = np.linspace(litres(300, 3), litres(300, 1), 80)
    curve = [(a, 300 * 0.08314462618 / a) for a in v]
    pts, now = [], v[0]
    for p in PRESSURES[1:]:
        pts += [(now, p), (litres(300, p), p)]
        now = litres(300, p)
    c.polygon([(v[0], 0), *pts, (v[-1], 0)], fill=tint(WORK, 0.75), color=None)
    c.path(curve, color=COOL, width=1.2)
    c.path(pts, color=WORK, width=2.2)
    c.segment((v[0], 3), (v[0], PRESSURES[1]), color=WORK, width=1.2, dash="dashed")
    for q in (curve[0], curve[-1]):
        c.point(q, color="ink", r=3.2)
    c.text((15.2, 0.55), STRUT + "the stairs: 2.40 kJ", color=WORK)
    c.text((14.6, 2.55), STRUT + "the curve of 300 K: 2.74 kJ", color=COOL, pos="right", gap=0)
    c.path([(14.5, 2.5), (12.2, 2.08)], color="muted", width=0.6)

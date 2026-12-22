"""P2, Chapter 8, fig:pro-ph-against-log-c. The pH of ethanoic acid on its way from undiluted vinegar to clean water."""

import math

from _p2_08 import ACID, KA, ph, weak_h

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

PKA = -math.log10(KA)
assert abs(ph(weak_h(1e-9)) - 7) < 0.003 and abs(ph(weak_h(1.0)) - PKA / 2) < 0.002      # the two ends


@figure("p2-08-ph-against-log-c", size=(0.85 * FULL, 2.9), kind="graph", aspect="auto",
        alt="The pH of ethanoic acid against the concentration from 1 to one billionth of a mole in a litre. The curve "
            "starts at 2.4 and follows a line that climbs half a step for each factor of ten. Near one hundred thousandth it "
            "bends to a line that climbs a full step, the line of a strong acid, and at pH 7 it turns flat along the "
            "line of pure water.")
def ph_against_log_c(c):
    pl.plot_frame(c, 0, 9, 0, 8, x="c", xunit="mol/L", y="\\mathrm{pH}", xticks=range(0, 10, 1),
                  xticklabels=["1"] + [f"10^{{-{k}}}" for k in range(1, 10)], yticks=range(0, 9, 2))
    c.segment((0, PKA / 2), (9, PKA / 2 + 4.5), color=ACID, width=0.9, dash="dashed")
    c.segment((0, 0), (8, 8), color="muted", width=0.9, dash="dashed")
    c.segment((0, 7), (9, 7), color="muted", width=0.9, dash="dotted")
    c.curve([(k / 10, ph(weak_h(10 ** (-k / 10)))) for k in range(91)], color="accent", width=1.8)
    c.point((-math.log10(0.83), ph(weak_h(0.83))), color="ink", r=2.8)
    c.text((0.2, 2.35), "vinegar", pos="below right", tick=True, gap=1)
    c.text((1.75, 1.35), "strong acid", pos="right", tick=True, color="muted")
    c.text((2.3, 7.05), "pure water", pos="above", tick=True, gap=1, color="muted")
    c.text((7.3, 5.75), "short formula", pos="below right", tick=True, color=ACID, gap=0)

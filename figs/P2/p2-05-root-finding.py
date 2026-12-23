"""P2, Chapter 5, fig:far-root-finding. The quotient of H2 + I2 <=> 2 HI grows from zero without a limit, so it meets K once."""

import math

from _p2_05 import BACKWARD, K_HI, X_ODD, q_hi

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

LOW, HIGH = -3, 4
XS = [i / 1000 for i in range(1, 1000)]
PTS = [(x, math.log10(q_hi(x, 1, 2))) for x in XS]
assert all(b[1] > a[1] for a, b in zip(PTS, PTS[1:], strict=False))        # it only grows


@figure("p2-05-root-finding", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The quotient on a log scale from 0.001 to 10,000 against the extent from 0 to 1 mole. The curve comes up from minus "
            "infinity at 0, grows all the way, and goes up without a limit at 1. It crosses the level K = 55 once, at 0.94.")
def root_finding(c):
    pl.plot_frame(c, 0, 1, LOW, HIGH, x="x", y="", xunit="mol", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=())
    for e in range(LOW, HIGH + 1):
        c.tick((0, e), (1, 0), 4)
        c.label((0, e), f"10^{{{e}}}" if e else "1", pos="left", gap=5)
    c.curve([p for p in PTS if LOW <= p[1] <= HIGH], color="accent")
    k = math.log10(K_HI)
    c.segment((0, k), (1, k), color=BACKWARD, width=1.0, dash="dashed")
    c.segment((X_ODD, LOW), (X_ODD, k), color="muted", width=0.7, dash="dashed")
    c.point((X_ODD, k), r=2.8)
    c.label((0.04, k), "K = 55", pos="above right", color=BACKWARD, gap=2)
    c.label((0.42, 0.2), r"Q_\mathrm{r}", pos="above left", color="accent", gap=2)
    c.text((X_ODD, LOW + 0.55), "0.94", pos="left", gap=4)

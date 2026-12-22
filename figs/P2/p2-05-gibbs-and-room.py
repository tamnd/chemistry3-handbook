"""P2, Chapter 5, fig:far-gibbs-and-room. The Gibbs energy of a mole of gas against its pressure, at 25 °C."""

import math

from _p2_05 import RT

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

STEP = RT * math.log(10)
assert f"{STEP:.1f}" == "5.7"
MARKS = ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"))


@figure("p2-05-gibbs-and-room", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The Gibbs energy of one mole of a gas, less its value at 1 bar, against the pressure from 0.001 to 10 bar on a log "
            "scale. A straight line rises through zero at 1 bar. It is at minus 17.1 kilojoules at 0.001 bar, minus 11.4 at 0.01, "
            "minus 5.7 at 0.1 and plus 5.7 at 10 bar.")
def gibbs_and_room(c):
    pl.plot_frame(c, -3, 1, -20, 10, x="p", y="", xunit="bar", xticks=(), yticks=(-20, -15, -10, -5, 0, 5, 10))
    c.label((-3, 10), r"G - G^\circ,\ \mathrm{kJ/mol}", pos="above right", gap=8)
    c.segment((-3, 0), (1, 0), color="muted", width=0.9)
    c.segment((-3, -3 * STEP), (1, STEP), color="accent", width=1.5)
    for e, w in MARKS:
        c.tick((e, -20), (0, 1), 4)
        c.text((e, -20), w, pos="below", gap=5)
        c.point((e, e * STEP), r=2.6, color="accent")
        if -3 < e < 1:
            c.text((e, e * STEP), f"{e * STEP:.1f}".replace("-", "−") if e else "0 at 1 bar", pos="below right", gap=4)
    c.arrow((-1.2, 5), (-2.8, 5), color="muted", width=1.0)
    c.text((-2.0, 5), "more room for each molecule", pos="above", gap=4, color="muted")

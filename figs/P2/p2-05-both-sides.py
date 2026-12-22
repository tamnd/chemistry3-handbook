"""P2, Chapter 5, fig:far-both-sides. Ester from acid and alcohol, and acid from ester and water: one end. Data of 1862."""

from _p2_05 import BACKWARD, DAYS, ester

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("p2-05-both-sides", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Moles of ester against the time from 0 to 800 days. A rising curve starts at zero, with nine measured points up to "
            "190 days, where it is at 0.50. A falling curve starts at one mole. Both curves come to 0.667.")
def both_sides(c):
    pl.plot_frame(c, 0, 800, 0, 1, x="t", y="", xunit="days", xticks=(0, 200, 400, 600, 800), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1))
    c.segment((0, 2 / 3), (800, 2 / 3), color="muted", width=0.8, dash="dashed")
    c.curve([(t, ester(t)) for t in range(0, 801, 4)], color="accent")
    c.curve([(t, ester(t, True)) for t in range(0, 801, 4)], color=BACKWARD)
    for t, x in DAYS:
        c.point((t, x), color="ink", r=2.0)
    c.text((255, 0.42), "from acid and alcohol", pos="right", gap=0, color="accent")
    c.text((150, 0.90), "from ester and water", pos="right", gap=0, color=BACKWARD)
    c.label((800, 2 / 3), r"\tfrac{2}{3}", pos="right")
    c.text((0, 1.0), "ester, mol", pos="above", gap=14)

"""P3, Chapter 4, fig:one-engine-between-two-baths. The account of the best round between 500 K and 300 K."""

from _p3_04 import QC, QH, ROUND, STOCK, bath, machine, page, say
from _p3_border import balance

from chb.figlib import WIDE, figure

H = 2.8
balance([QH, QC, -ROUND], 0)


@figure("p3-04-engine-between-two-baths", size=(WIDE, H), kind="drawing",
        alt="An engine between a hot bath of 500 kelvin and a cold bath of 300 kelvin. A broad arrow of 2882 joules enters from above, an arrow of 1729 joules leaves to "
            "the cold bath, and an arrow of 1153 joules of work leaves to the right.")
def engine(c):
    page(c, WIDE, H)
    bath(c, 0.6, 9.4, 6.55, "hot bath, 500 K", True)
    bath(c, 0.6, 9.4, 0.5, "cold bath, 300 K", False)
    c.rounded_rect(2.9, 2.35, 5.9, 4.7, 0.18, color=STOCK, width=1.4, dash="dashed")
    machine(c, 4.4, 3.52, 6.24, 0.81, qh=QH, qc=QC, w=-ROUND, full=QH, r=0.85, broad=0.5, reach=2.9, names=("", "", ""), words="engine")
    say(c, 5.05, 5.5, rf"$q_\mathrm{{h}} = +{QH:.0f}$ J", "#BE123C", "right")
    say(c, 5.05, 1.55, rf"$q_\mathrm{{c}} = {QC:.0f}$ J", "#BE123C", "right")
    say(c, 6.15, 4.15, rf"$w = -{ROUND:.0f}$ J", "#1D4ED8", "right")

"""P1, Chapter 8, fig:pul-two-roads-zeff. The effective charge from the price and from the rules of Slater, H to Ca."""

from _p1_08 import LEFT, PUSH, ROW, road, slater

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-08-two-roads-zeff", size=(FULL, 3.1), kind="graph",
        alt="The effective charge of the outer electron for the elements hydrogen to calcium, found in two ways. By the "
            "rules of Slater it climbs evenly in each row, to 5.85 at neon and 6.75 at argon, and drops back at lithium, "
            "sodium and potassium. From the price it climbs more slowly, to 2.5 at neon and 3.2 at argon, with small dips. "
            "At the start of each row the two are close.")
def two_roads(c):
    f = ph.Frame(c, (0, 20.6), (0, 7.2), box=(0, 0, 11.6, 5.4))
    f.axes("", r"Z_\mathrm{eff}", "", "", xticks=range(1, 21), yticks=range(0, 8), grid=False,
           xticklabels=[rf"\smash[b]{{\mathrm{{{s}}}}}" for s in ROW])
    for a, b in ((1, 2), (3, 10), (11, 18), (19, 20)):
        zs = range(a, b + 1)
        f.curve((list(zs), [slater(z)[2] for z in zs]), color=PUSH, width=0.9, dash="dashed")
        f.curve((list(zs), [road(ROW[z - 1]) for z in zs]), color=LEFT, width=1.2)
    for z, s in enumerate(ROW, 1):
        c.point(f(z, slater(z)[2]), color=PUSH, hollow=True, r=2.2)
        c.point(f(z, road(s)), color=LEFT, r=2.2)
    c.text(f(6.2, 4.6), "rules of Slater", pos="left", color=PUSH)
    c.text(f(8.3, 1.45), "from the price", pos="below", color=LEFT)

"""T1, Chapter 4, Section 2. fig:rxb-extent-lines. What leaves the ammonia box against the extent."""

from _t1 import GREY, page, words
from _t1_04 import GAS, react

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.4
FEED, NU = {"N2": 100, "H2": 240, "NH3": 0}, {"N2": -1, "H2": -3, "NH3": 2}
END = min(FEED[s] / -k for s, k in NU.items() if k < 0)
assert END == 80 and react(FEED, (END, NU)) == {"N2": 20, "H2": 0, "NH3": 160}


@figure("t1-04-extent-lines", size=(FULL, H), kind="graph",
        alt="The flow that leaves the box in moles per second against the extent from 0 to 80 moles per second. Hydrogen begins at 240 and falls to zero at the extent 80. Nitrogen begins at 100 and falls to 20. Ammonia begins at zero and rises to 160. A dashed upright line at the extent 20 crosses them at 180, 80 and 40. At 80 the hydrogen has run out.")
def way(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 100), (0, 250), box=(1.5, 1.2, 10.3, 7.7))
    f.axes(r"\dot\xi", r"\dot n_\mathrm{out}", "mol/s", "mol/s", xticks=range(0, 101, 20), yticks=range(0, 251, 50))
    for s, dash in (("H2", "solid"), ("N2", "dashed"), ("NH3", "solid")):
        c.path([f(0, FEED[s]), f(END, FEED[s] + NU[s] * END)], color=GAS[s], width=2.0, dash=dash)
    out = react(FEED, (20, NU))
    c.path([f(20, 0), f(20, 235)], color=GREY, width=0.9, dash="dashed")
    for s, v in out.items():
        c.point(f(20, v), color=GAS[s], r=2.6)
    words(c, *f(21.5, 192), "hydrogen: 3 down for each step", pos="right", colour=GAS["H2"])
    words(c, *f(21.5, 107), ["nitrogen:", "1 down"], pos="right", colour=GAS["N2"])
    words(c, *f(82, 160), ["ammonia:", "2 up"], pos="right", colour=GAS["NH3"])
    c.path([f(80, 0), f(80, 160)], color=GREY, width=0.9, dash="dotted")
    words(c, *f(82, 30), ["the hydrogen", "lands first"], pos="right")

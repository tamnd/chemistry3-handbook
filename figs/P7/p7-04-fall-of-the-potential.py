"""P7, Chapter 4, fig:lay-fall-of-the-potential. The potential from the metal into the water for a step of 0.2 V."""

from _p7 import STRUT, page
from _p7_04 import fall, in_cloud, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STEP, GAP = 0.2, 0.3                                                        # V, nm
LINES = ((0.1, "solid", "0.1 mol/L"), (0.01, "dashed", "0.01"), (0.001, "dash dot", "0.001"))
assert [round(1000 * in_cloud(c, STEP)) for c, _, _ in LINES] == [40, 77, 115]


@figure("p7-04-fall-of-the-potential", size=(FULL, 2.8), kind="graph",
        alt="The potential in millivolts against the distance from the metal, from 0 to 6 nanometres. In a narrow grey band, 0.3 nanometres wide, all curves "
            "fall in a straight line from 200: to 40 in 0.1 mol/L, to 77 in 0.01 and to 115 in 0.001. Then they bend to zero, the last one most slowly.")
def falls(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (-0.5, 6), (0, 0.22), box=(1.5, 1.25, 12.2, 6.2))
    c.path([f(-0.5, 0), f(0, 0), f(0, 0.22), f(-0.5, 0.22)], closed=True, color=None, fill="#C3C7CC")
    c.path([f(0, 0), f(GAP, 0), f(GAP, 0.22), f(0, 0.22)], closed=True, color=None, fill="#E8EAED")
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 0.05, 0.1, 0.15, 0.2), yticklabels=["0", "50", "100", "150", "200"], over=0.15)
    names(c, f, "distance from the metal, nm", "potential, mV")
    c.segment(f(-0.5, STEP), f(0, STEP), width=1.6)
    for k, (conc, dash, words) in enumerate(LINES):
        start = in_cloud(conc, STEP)
        xs = [0.05 * j for j in range(115)]
        f.curve(([0, GAP, *(GAP + x for x in xs)], [STEP, start, *(fall(start, conc, x) for x in xs)]), dash=dash,
                color="accent" if k == 0 else "ink", width=1.6 if k == 0 else 1.2)
        at = (1.15, 2.3, 3.6)[k]
        c.text(f(at, fall(start, conc, at - GAP)) + (0.05, 0.02), STRUT + words, pos="above right", gap=0, color="accent" if k == 0 else "ink")
    c.text(f(0.45, 0.19), STRUT + "narrow light band: the hard layer", pos="right", gap=0)

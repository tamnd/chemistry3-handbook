"""P2, Chapter 6, fig:fas-energy-distribution. Ten degrees hardly change the curve and double its far tail."""

import math

from _p2_06 import MARK, R, ZERO_C

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

EA_50 = 50.0                                           # kJ/mol
COLD, WARM = R * (ZERO_C + 25), R * (ZERO_C + 35)      # RT in kJ/mol
RED = "#B3471B"


def share(e, rt):
    """The part of the meetings per kJ/mol with the energy e along the line of centres; its tail is exp(-e/RT)."""
    return math.exp(-e / rt) / rt


assert round(math.exp(-EA_50 / WARM) / math.exp(-EA_50 / COLD), 1) == 1.9


@figure("p2-06-energy-distribution", size=(FULL, 2.6), panels=2, aspect="auto", share=False, kind="graph",
        alt="Two graphs of the share of the meetings against their energy, each at 25 and 35 degrees Celsius. Left, "
            "from 0 to 15 kJ/mol, the two curves nearly cover each other. Right, from 46 to 60 kJ/mol and much "
            "enlarged, the curve for 35 degrees is twice as high, and the areas beyond 50 kJ/mol are shaded.")
def energy_distribution(a, b):
    pl.plot_frame(a, 0, 15, 0, 0.45, x="E", y="", xunit="kJ/mol", xticks=(0, 5, 10, 15), yticks=(0, 0.2, 0.4))
    pl.plot_frame(b, 44, 60, 0, 30, x="E", y="", xunit="kJ/mol", xticks=(45, 50, 55, 60), yticks=(0, 10, 20, 30))
    for rt, colour, words, dash in ((WARM, RED, "35 °C", "solid"), (COLD, MARK, "25 °C", "dashed")):
        a.curve([(0.1 * i, share(0.1 * i, rt)) for i in range(151)], color=colour, dash=dash, width=1.2)
        far = [(e, 1e10 * share(e, rt)) for e in (44 + 0.1 * i for i in range(161))]
        tail = [p for p in far if p[0] >= EA_50 - 1e-9]
        b.region([(EA_50, 0), *tail, (60, 0)], color=colour, k=0.72 if colour == RED else 0.55)
        b.curve([p for p in far if p[1] <= 30], color=colour, dash=dash, width=1.4)
        at = 52.2 if colour == RED else 48.3
        b.text((at, 1e10 * share(at, rt)), words, pos="above right" if colour == RED else "below left", color=colour, gap=3)
    a.text((1.8, share(1.8, WARM)), "25 °C and 35 °C", pos="above right", gap=3)
    b.segment((EA_50, 0), (EA_50, 27), width=0.9)
    b.label((EA_50, 27), r"E_\mathrm{a}", pos="above right", gap=1)
    a.text((0, 0.45), "share per kJ/mol", pos="above right", gap=5)
    b.text((44, 30), "share per kJ/mol", pos="above right", gap=5)
    a.caption, b.caption = "share of the meetings", r"the far tail, $10^{10}$ times enlarged"

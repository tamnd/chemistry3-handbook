"""P7, Chapter 8, fig:wal-one-number-changes. An invented course of the ease of two ions, and the voltage that follows from Goldman's equation."""

import math

from _p7 import CATION, GREY, STRUT, page
from _p7_08 import FIBRE, SEA, WARM, balance, eases, names, signal

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TS = [0.02 * k for k in range(251)]
E_K, E_NA = balance(SEA["K"], FIBRE["K"], WARM), balance(SEA["Na"], FIBRE["Na"], WARM)
assert all(E_K < signal(t) < E_NA for t in TS) and 35 < max(signal(t) for t in TS) < 39


@figure("p7-08-one-number-changes", size=(FULL, 3.5), kind="graph",
        alt="Two graphs with the same time from 0 to 5 milliseconds. Above: the ease of sodium starts at 0.04, jumps to 20, falls to 0.001 and comes slowly back; "
            "the ease of potassium stays near 1 and rises to 1.8 for a while. Below: the voltage starts at minus 60, jumps to plus 38, falls to about "
            "minus 74 and comes back. Dashed lines show the balances of sodium at plus 47 and of potassium at minus 90.")
def number(c):
    page(c, FULL, 3.5)
    f = ph.Frame(c, (0, 5), (-3.3, 1.7), box=(1.7, 5.2, 10.6, 8.05))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), xticklabels=("",) * 6, yticks=(-3, -2, -1, 0, 1), yticklabels=("0.001", "", "0.1", "", "10"), xat=-3.3, over=0.05)
    f.curve((TS, [math.log10(eases(t)[1]) for t in TS]), color=CATION, width=1.8, dash="dashed")
    f.curve((TS, [math.log10(eases(t)[0]) for t in TS]), color=CATION, width=1.8)
    names(c, f, "", "ease (potassium at rest = 1)", up=0.2)
    g = ph.Frame(c, (0, 5), (-100, 60), box=(1.7, 1.2, 10.6, 4.35))
    g.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=(-80, -40, 0, 40), xat=-100, over=0.05)
    names(c, g, "time, ms", "inside minus outside, mV", down=0.8, up=0.15)
    for e, words in ((E_K, "potassium at rest"), (E_NA, "sodium at rest")):
        c.segment(g(0, e), g(5, e), color=GREY, width=0.9, dash="dotted")
        c.text(g(5, e), STRUT + words, pos="right", gap=4, color="mutedtext")
    g.curve((TS, [signal(t) for t in TS]), color="accent", width=2.2)
    c.text(f(5, math.log10(eases(5)[0])), STRUT + "potassium", pos="right", gap=4, color=CATION)
    c.text(f(5, math.log10(eases(5)[1])), STRUT + "sodium", pos="right", gap=4, color=CATION)

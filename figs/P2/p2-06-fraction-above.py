"""P2, Chapter 6, fig:fas-fraction-above. The far tail at 25 and 35 °C, and its place on the straight line of ln f.

The still picture of interactive/fraction-above, with an activation energy of 50 kJ/mol.
"""

import math

from _p2_06 import MARK, R, ZERO_C

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

EA_50, TIMES = 50.0, 1e8                               # kJ/mol; the tail is drawn so many times enlarged
RED = "#B3471B"
TEMPS = ((35, RED, "solid"), (25, MARK, "dashed"))


def fraction(celsius):
    return math.exp(-EA_50 / (R * (celsius + ZERO_C)))


assert [round(1e9 * fraction(t), 1) for t in (25, 35)] == [1.7, 3.3]


@figure("p2-06-fraction-above", size=(FULL, 2.7), panels=2, ratios=(4, 3), aspect="auto", share=False, kind="graph",
        alt="Left, the share of the meetings against their energy at 25 and 35 degrees Celsius. The curves fall to "
            "nothing before 20 kJ/mol; beyond 50 kJ/mol the tails are drawn a hundred million times enlarged, and the one "
            "for 35 degrees is twice as high. Right, the part of the meetings beyond 50 kJ/mol on a log axis against one "
            "over the temperature: a straight line with two points, 1.7 and 3.3 in a billion.")
def fraction_above(a, b):
    pl.plot_frame(a, 0, 70, 0, 0.42, x="E", y="", xunit="kJ/mol", xticks=(0, 20, 40, 60), yticks=())
    for t, colour, dash in TEMPS:
        rt = R * (t + ZERO_C)
        share = lambda e, rt=rt: math.exp(-e / rt) / rt         # noqa: E731
        a.curve([(0.25 * i, share(0.25 * i)) for i in range(121)], color=colour, dash=dash, width=1.2)
        tail = [(e, TIMES * share(e)) for e in (EA_50 + 0.25 * i for i in range(73))]
        a.region([(EA_50, 0), *tail, (68, 0)], color=colour, k=0.72 if colour == RED else 0.5)
        a.curve(tail, color=colour, dash=dash, width=1.4)
        a.text(tail[4 if t == 25 else 1], f"{t} °C", pos="below left" if t == 25 else "above right", color=colour, gap=3)
        x = 1000 / (t + ZERO_C)
        b.point((x, math.log(fraction(t))), color=colour, r=2.6)
        b.text((x, math.log(fraction(t))), f"{t} °C: ${1e9 * fraction(t):.1f} \\times 10^{{-9}}$",
               pos="above right", color=colour, gap=3)
    a.segment((EA_50, 0), (EA_50, 0.3), width=0.9)
    a.label((EA_50, 0.3), r"E_\mathrm{a}", pos="above", gap=2)
    a.text((EA_50, 0.25), r"tail $\times\,10^8$", pos="right", gap=4)
    ks = (-10, -9, -8)
    pl.plot_frame(b, 3.0, 3.7, math.log(5e-11), math.log(2.5e-8), x="1000/T", y="f", xunit="K^{-1}",
                  xticks=(3.0, 3.2, 3.4, 3.6), yticks=[k * math.log(10) for k in ks],
                  yticklabels=[f"10^{{{k}}}" for k in ks])
    b.curve([(x, -EA_50 * x / (1000 * R)) for x in (3.0, 3.7)], color="muted", width=1.0)
    a.text((0, 0.42), "share per kJ/mol", pos="above right", gap=5)
    a.caption, b.caption = "share of the meetings", r"the part beyond $E_\mathrm{a}$"

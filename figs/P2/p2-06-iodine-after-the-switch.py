"""P2, Chapter 6, fig:fas-iodine-after-the-switch. After the switch 1/a is a straight line: the reaction has order 2."""

from _p2_06 import IODIDE, KS, M3, MARK, TS3

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

HALF = 1 / (2 * KS * M3)                               # s, half of the iodide is used up so long after the switch
END = 600


def iodide(t):
    """The iodide of the third mixture of 2019 at the time t (mol/L): level, then da/dt = -2 ks a^2."""
    return M3 / (1 + 2 * KS * M3 * max(t - TS3, 0))


assert round(HALF) == 128 and abs(iodide(TS3 + HALF) - M3 / 2) < 1e-12


@figure("p2-06-iodine-after-the-switch", size=(FULL, 2.5), panels=2, aspect="auto", share=False, kind="graph",
        alt="Left, the iodide against time: level at 6.9 mmol/L until the switch at 121 seconds, then a falling curve, "
            "half gone 128 seconds after the switch. Right, one over the iodide: level until the switch, then a "
            "straight line that rises.")
def after_the_switch(a, b):
    ts = [0, TS3] + [TS3 + 5 * i for i in range(1, 96)]
    for c, f, top, step, name, unit in ((a, lambda x: 1000 * x, 8, 2, "a", "mmol/L"),
                                        (b, lambda x: 0.001 / x, 0.8, 0.2, "1/a", "L/mmol")):
        ticks = [round(step * i, 1) for i in range(round(top / step) + 1)]
        pl.plot_frame(c, 0, END, 0, top, x="t", y=name, xunit="s", yunit=unit, xticks=range(0, END + 1, 200),
                      yticks=ticks)
        c.helper((TS3, 0), (TS3, f(iodide(TS3))))
        c.curve([(t, f(iodide(t))) for t in ts if t <= END], color=IODIDE, width=1.6)
        c.point((TS3, f(M3)), color=IODIDE)
        c.point((TS3 + HALF, f(M3 / 2)), color=MARK, r=2.2)
    a.text((TS3 + 6, 0.35), "switch", pos="right", gap=2)
    b.text((TS3 + 6, 0.035), "switch", pos="right", gap=2)
    a.text((TS3 + HALF, 3.75), "half is left", pos="right", color=MARK, gap=6)
    a.text((TS3 + HALF, 4.6), f"{HALF:.0f} s later", pos="right", color=MARK, gap=6)
    b.text((TS3 + HALF, 0.29), "twice as high", pos="below right", color=MARK, gap=4)
    a.caption, b.caption = "a curve", "a straight line"

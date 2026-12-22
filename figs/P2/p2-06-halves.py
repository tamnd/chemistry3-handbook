"""P2, Chapter 6, fig:fas-halves. Run 26: each half of what is left takes the same time."""

import numpy as np
from _p2_06 import LEFT26, MARK, N2O5, T26, left26, time26

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

START = float(LEFT26[0])                               # mmHg, the first reading, at 3 min
LEVELS = [START / 2 ** n for n in range(4)]
TIMES = [time26(p) for p in LEVELS]                    # min, read between two lines of the table
STEPS = [b - a for a, b in zip(TIMES, TIMES[1:], strict=False)]
assert START == 258.4 and [round(s, 1) for s in STEPS] == [7.5, 7.6, 7.8]


@figure("p2-06-halves", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph of the pressure of N2O5 that is left against time. From the first reading, 258.4 mmHg at 3 minutes, "
            "three stairs go down to 129.2, 64.6 and 32.3 mmHg. Each stair is half as high as the one before, and "
            "each is about as wide: 7.5, 7.6 and 7.8 minutes.")
def halves(c):
    pl.plot_frame(c, 0, 40, 0, 300, x="t", y="p", xunit="min", yunit="mmHg", xticks=range(0, 41, 10), yticks=[0],
                  grid=False)
    for p in LEVELS:
        c.tick((0, p), (1, 0))
        c.label((0, p), f"{p:.1f}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.curve([(x, left26(x)) for x in np.linspace(2.4, 39.5, 200)], color=N2O5, width=0.8)
    for n in range(3):
        a, b, p, q = TIMES[n], TIMES[n + 1], LEVELS[n], LEVELS[n + 1]
        c.segment((0, p), (a, p), color="muted", width=0.5, dash="dashed")
        c.segment((a, p), (a, q), color="muted", width=0.7, dash="dashed")
        c.arrow((a, q), (b, q), color=MARK, width=1.3)
        c.label((a if n else (a + b) / 2, q) if n < 2 else (a, q), rf"{STEPS[n]:.1f}\,\mathrm{{min}}",
                pos="below" if n == 0 else "below right", color=MARK, gap=4)
    c.segment((0, LEVELS[3]), (TIMES[2], LEVELS[3]), color="muted", width=0.5, dash="dashed")
    c.points(list(zip(T26, LEFT26, strict=True)), color=N2O5)
    c.text((13.2, 105), r"N$_2$O$_5$ that is left", pos="above right", color=N2O5)

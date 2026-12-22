"""P2, Chapter 6, fig:fas-clock-dials. The curves of the clock and a glass for each minute: the blue comes at the switch.

The still picture of interactive/clock-dials: the third mixture of kerr2019.
"""

from _p2_06 import C3, IODINE, M3, STARCH, TS3, VITC, clock

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as pl

T, _, IODINE_C, VITC_C = clock(C3, M3)
STEP = 500                                             # one point of the curve for each 5 s


@figure("p2-06-clock-dials", size=(FULL, 2.8), kind="graph",
        alt="Above, six glasses, one for each minute from 0 to 300 seconds: the glasses at 0, 60 and 120 seconds are "
            "clear, those at 180, 240 and 300 are blue. Below, on the same time axis, vitamin C falls in a straight "
            "line to zero at 121 seconds, and from then on iodine rises.")
def clock_dials(c):
    f = pl.Frame(c, (0, 300), (0, 4), box=(0, 0, 20, 6.4))
    f.axes("t", "c", "s", "mmol/L", xticks=range(0, 301, 60), yticks=range(5), over=0.7)
    for y, colour in ((VITC_C, VITC), (IODINE_C, IODINE)):
        c.curve(f.pts(T[::STEP], 1000 * y[::STEP]), color=colour, width=1.7)
    c.text(f(50, 2.0), "vitamin C", color=VITC, pos="above right", gap=5)
    c.text(f(230, 1.5), "iodine", color=IODINE, pos="above left", gap=5)
    c.path([f(TS3, 0), f(TS3, 4)], color="muted", width=0.7, dash="dashed")
    c.text(f(TS3, 3.6), f"the switch: {TS3:.0f} s", pos="right", gap=4)
    for t in range(0, 301, 60):
        x, y, w = f(t, 0)[0] - 0.85, 8.3, 1.7
        blue = t > TS3
        c.path([(x, y + 1.6), (x, y), (x + w, y), (x + w, y + 1.6)], color=None, closed=True, layer=BACK,
               fill=tint(STARCH, 0.12) if blue else tint("muted", 0.92))
        c.segment((x, y + 1.6), (x + w, y + 1.6), color="muted", width=0.5)
        c.path([(x, y + 2.2), (x, y), (x + w, y), (x + w, y + 2.2)], width=0.9)

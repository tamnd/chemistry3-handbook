"""P2, Chapter 6, fig:fas-curves-of-the-clock. Iodide stays, vitamin C falls on a line, and iodine waits for its end."""

from _p2_06 import C3, IODIDE, IODINE, M3, TS3, VITC, clock

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

T, A, B, C = clock(C3, M3)                             # mol/L, one row for each 0.01 s
STEP = 250                                             # one point of a curve for each 2.5 s


@figure("p2-06-curves-of-the-clock", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph of three concentrations against time from 0 to 300 seconds. Iodide stays at 6.9 millimoles per "
            "litre, vitamin C falls on a straight line from 3.3 to zero, and iodine stays at zero. At 121 seconds "
            "everything changes: the vitamin C is gone, iodine rises and iodide falls.")
def curves_of_the_clock(c):
    i60 = round(60 / 0.01)
    assert A[i60] > 0.999 * M3 and B[i60] < 3e-6       # before the switch iodide keeps its value and iodine is rare
    assert abs(C[i60] - (C3 - C3 * 60 / TS3)) < 0.004 * C3
    pl.plot_frame(c, 0, 300, 0, 8, x="t", y="c", xunit="s", yunit="mmol/L", xticks=range(0, 301, 60), yticks=range(0, 9, 2))
    c.segment((TS3, 0), (TS3, 8), color="muted", width=0.7, dash="dashed")
    c.text((TS3, 7.6), f"the switch: {TS3:.0f} s", pos="right", gap=4)
    for y, colour, words, at, pos in ((A, IODIDE, "iodide", (60, 6.9), "below"), (C, VITC, "vitamin C", (50, 1.95), "above right"),
                                      (B, IODINE, "iodine", (240, 1.65), "below right")):
        c.curve(list(zip(T[::STEP], 1000 * y[::STEP], strict=True)), color=colour, width=1.7)
        c.text(at, words, color=colour, pos=pos, gap=5)

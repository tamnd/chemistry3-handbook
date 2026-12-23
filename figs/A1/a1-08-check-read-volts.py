"""A1, Chapter 8, fig:rdx-check-volts. A computed curve without names: the end at 30.0 mL, the pairs at 0.767 and 1.45 V."""

from _a1_08 import FE, curve, graph, page, volts

from chb.figlib import FULL, figure

H = 2.45
UP = 1.45                                 # V, invented
assert abs(volts(15, 30, FE, UP) - FE) < 1e-4 and abs(volts(60, 30, FE, UP) - UP) < 1e-4 and volts(29.9, 30, FE, UP) < 1.05 < volts(30.1, 30, FE, UP)


@figure("a1-08-check-read-volts", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve of the potential against the volume from 0 to 70 millilitres, without names. It passes 0.77 volts at 15 millilitres, jumps from about "
            "0.9 to 1.3 volts at 30 millilitres, and reaches 1.45 volts at 60 millilitres.")
def check(c):
    page(c, FULL, H)
    f = graph(c, (0, 72), (0.6, 1.6), (1.2, 1.15, 12.9, 5.3), "volume from the burette, mL", "potential, V", range(0, 71, 5), (0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6),
              ylabels=["0.6", "", "0.8", "", "1.0", "", "1.2", "", "1.4", "", "1.6"])
    f.curve(curve(30, FE, UP, 71, 0.2), color="ink", width=2.0)

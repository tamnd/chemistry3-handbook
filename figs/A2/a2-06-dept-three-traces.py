"""A2, Chapter 6, fig:cnm-dept-traces. The three measured curves of linalool (record 1138 of the BMRB, 500 MHz, CDCl3): all carbon atoms, DEPT-90 and
DEPT-135. Each has the height of its own tallest line. The solvent is grey and cut off."""

from _a2 import page
from _a2_06 import trace, words

from chb.figlib import FULL, figure

H = 3.6


@figure("a2-06-dept-three-traces", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Three measured spectra of linalool. Above: ten lines upward and the grey solvent at 77. Middle, DEPT-90: two high lines at 145 and 124 and small remains at 112, 42 and 23. "
            "Below, DEPT-135: five lines upward at 145, 124, 27.9, 25.7 and 17.7, and three downward at 112, 42 and 22.8.")
def traces(c):
    page(c, FULL, H)
    box = lambda y, h: (0.4, 13.06, y, y + h)
    trace(c, box(6.75, 1.95), "001138", 0.36, 160, 0, grey=((78, 76),), ticks=(), axis="", mark=False)
    words(c, 13.06, 8.85, "all carbon atoms", pos="left", gap=0)
    trace(c, box(4.75, 1.35), "001138-dept90", 1.05, 160, 0, base=0.05, ticks=(), axis="", mark=False)
    words(c, 13.06, 6.25, "DEPT-90: only CH", pos="left", gap=0)
    trace(c, box(1.15, 3.0), "001138-dept135", 2.1, 160, 0, base=0.5, ticks=(150, 100, 50, 0), mark=False)
    words(c, 13.06, 4.2, "DEPT-135: CH and CH$_3$ up, CH$_2$ down", pos="left", gap=0)

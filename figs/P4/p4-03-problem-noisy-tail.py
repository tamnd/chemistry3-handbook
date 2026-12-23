"""P4, Chapter 3, fig:hon-problem-noisy-tail. Five logarithms with their uncertainties and three lines."""

from _p4_03 import BACK, FORWARD, HIDDEN, USED, WIDE, frame, line, np, page

from chb.figlib import figure

T, C = np.arange(0, 41, 10.0), np.array([80.0, 41, 19, 11, 2])             # invented, each with an uncertainty of 2
Y = np.log(C)
EQUAL, EARNED, FOUR = line(T, Y), line(T, Y, C ** 2), line(T[:4], Y[:4])
assert [f"{-a.b:.4f}" for a in (EQUAL, EARNED, FOUR)] == ["0.0869", "0.0689", "0.0672"]


@figure("p4-03-problem-noisy-tail", size=(WIDE, 2.6), kind="graph",
        alt="ln c against the time with five rings. The last one lies low, at 0.7, with a bar of 1 to each side. A line with equal votes for all five "
            "bends down to it. Two lines, with earned votes and through the first four, lie close to each other and pass at the top of its bar.")
def tail(c):
    page(c, WIDE, 2.6)
    f = frame(c, (0, 44), (-0.6, 5), (1.0, 0.95, 9.2, 5.85))
    f.axes("t", "\\ln c", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 1, 2, 3, 4, 5), over=0.2)
    for a, colour, dash in ((EQUAL, BACK, "solid"), (EARNED, FORWARD, "solid"), (FOUR, HIDDEN, "dashed")):
        c.segment(f(0, a.a), f(43, a.a + 43 * a.b), color=colour, width=1.1, dash=dash)
    f.errorbars(T, Y, yerr=2 / C, color=USED, hollow=True, r=2.0)
    c.text(f(22, 4.3), "earned votes", pos="right", gap=0, color=FORWARD)
    c.text(f(22, 3.75), "first four", pos="right", gap=0, color=HIDDEN)
    c.text(f(9, 1.0), "equal votes", pos="right", gap=0, color=BACK)

"""Q1, Chapter 4, fig:vib-check-rotor. The turning levels of HCl (A) and I2 (B) on one scale of energy."""

from _q1_04 import GREY, INK, NEAR, TOTAL, con, frame, page, rungs, text

from chb.figlib import figure

H = 2.8
TOP = 230.0
A, B = con("HCl", "be"), con("I2", "be")
assert 10 < A < 11 and B < 0.04


@figure("q1-04-check-rotor", size=(NEAR, H), kind="graph",
        alt="Two ladders on a scale from 0 to 230 per centimetre. A has five levels with wide and growing steps, at 0, 21, 64, 127 and 212. The levels of B lie so close that only a grey band can be seen.")
def two(c):
    page(c, NEAR, H)
    f = frame(c, (0, 10), (0, TOP), (1.35, 0.95, 10.6, 6.0))
    f.axes("", r"\mathrm{energy}", "", r"\mathrm{cm^{-1}}", xticks=(), yticks=(0, 50, 100, 150, 200), grid=False, over=(0.05, 0.25))
    for j in range(8):
        e = A * j * (j + 1)
        if e < TOP:
            rungs(c, f(1.2, 0)[0], f(4.0, 0)[0], [f(0, e)[1]])
    j = 0
    while B * j * (j + 1) < TOP:                                   # all of them: at the bottom they run together
        rungs(c, f(5.8, 0)[0], f(8.6, 0)[0], [f(0, B * j * (j + 1))[1]], color=GREY, width=0.5)
        j += 1
    rungs(c, f(5.8, 0)[0], f(8.6, 0)[0], [f(0, 0)[1]], color=TOTAL, width=1.2)
    text(c, f(2.6, 0)[0], 0.45, "A", INK, size="normalsize")
    text(c, f(7.2, 0)[0], 0.45, "B", INK, size="normalsize")

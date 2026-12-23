"""Q1, Chapter 4, fig:vib-last-rung. Each step of H2 against its number, and the straight line of the two constants 4401 and 121.3."""

from _q1_04 import GREY, INK, KINETIC, MOST, TOTAL, con, frame, page, text
from _q1_04h2 import STEPS

from chb.figlib import figure

H = 2.8
W, X = con("H2", "we"), con("H2", "wexe")
line = lambda n: W - 2 * X * n
END = W / (2 * X)
assert round(W) == 4401 and round(X, 1) == 121.3 and round(END, 1) == 18.1
assert all(abs(line(n) / s - 1) < 0.04 for n, s in enumerate(STEPS[:11], 1)) and abs(line(12) / STEPS[11] - 1) > 0.04


@figure("q1-04-last-rung", size=(MOST, H), kind="graph",
        alt="Fourteen points: the step in H2 against its number. They fall from 4163 at the first step to 619 at the last. A straight line fits the first eleven, and then the points fall below it. The line reaches zero at 18.1.")
def rung(c):
    page(c, MOST, H)
    f = frame(c, (0, 20), (0, 5000), (1.45, 0.95, 10.8, 6.1))
    f.axes(r"\mathrm{number\ of\ the\ step},\ v+1", r"\mathrm{size}", "", r"\mathrm{cm^{-1}}", xticks=(0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20), yticks=(0, 1000, 2000, 3000, 4000, 5000), over=(0.05, 0.25))
    c.segment(f(0, W), f(END, 0), color=GREY, width=1.5, dash="dashed")
    for n, s in enumerate(STEPS, 1):
        c.circle(f(n, float(s)), 0.09, n=30, color=TOTAL, fill=TOTAL)
    c.circle(f(END, 0), 0.11, n=40, color=KINETIC, fill="white", width=1.4)
    text(c, *f(END, 0), "18.1", KINETIC, "above right", gap=4)
    text(c, *f(6.2, 3150), "line from two constants", GREY, "right", gap=0)
    text(c, *f(11.3, 1250), "real steps", INK, "left", gap=6)
    text(c, *f(14, float(STEPS[-1])), "last", INK, "left", gap=5)

"""P4, Chapter 14, fig:osc-one-push. The same push for the equations of Lotka and for the model of Field and Noyes."""

from _p4_14 import BACK, FULL, HIDDEN, frame, lotka, noyes, page, trace

from chb.figlib import figure

A = lotka(1.4, 1, 14)
B = lotka(A[-1][1] + 1.4, A[-1][2], 26)
C = noyes(1.0, 0.0396, 0.3, 14)
D = noyes(1.0, C[-1][1], C[-1][2] + 0.25, 26)


@figure("p4-14-one-push-tells", size=(FULL, 2.3), kind="graph",
        alt="Two graphs against the time, each with a push in the middle, marked with an arrow. Left, the loops of Lotka: small waves before the push and "
            "large waves after it to the end. Right, a limit cycle: equal waves before the push, one late wave after it, and then the same waves as "
            "before.")
def push(c):
    page(c, FULL, 2.3)
    for x, words, one, two, i, top in ((1.0, "loops of Lotka", A, B, 1, 4), (7.8, "a limit cycle", C, D, 2, 0.6)):
        f = frame(c, (0, 40), (0, top), (x, 1.0, x + 5.0, 4.5))
        f.axes("t" if i == 1 else "\\tau", "x" if i == 1 else "z", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, top / 2, top), over=0.15)
        trace(c, f, [r[0] for r in one[::5]], [r[i] for r in one[::5]], color=HIDDEN, width=1.2)
        trace(c, f, [14 + r[0] for r in two[::5]], [r[i] for r in two[::5]], color=HIDDEN, width=1.2)
        c.path([(f(14, 0)[0], 5.0), (f(14, 0)[0], 4.4)], color=BACK, width=1.6, arrow="->")
        c.text((f(14, 0)[0] + 0.2, 4.85), "push", pos="right", gap=0, color=BACK)
        c.text((x + 3.8, 5.45), words, pos="center")

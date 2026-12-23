"""P4, Chapter 14, fig:osc-push. The still picture of the moving figure: a push of 1 in x, one unit after the start."""

from _p4_14 import BACK, FULL, GREY, HIDDEN, frame, lotka, once, page, trace

from chb.figlib import figure

FIRST, P1 = once(2)
WHEN = 1.0
BEFORE = lotka(2, 1, WHEN)
AT = BEFORE[-1][1:]
AFTER = lotka(AT[0] + 1.0, AT[1], 16 - WHEN)


@figure("p4-14-push-the-loop", size=(FULL, 2.7), kind="graph",
        alt="Left, a map with a grey loop, a red arrow that pushes the state to the right, and a second larger loop on which the state goes on. Right, "
            "x against the time: small waves before the push, and larger waves after it that do not get smaller again.")
def push(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 4), (0, 4), (1.0, 1.0, 6.2, 6.2))
    f.axes("x", "y", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 1, 2, 3, 4), over=0.15)
    trace(c, f, [r[1] for r in FIRST], [r[2] for r in FIRST], color=GREY, width=1.2)
    trace(c, f, [r[1] for r in AFTER[:4500]], [r[2] for r in AFTER[:4500]], color=HIDDEN, width=1.5)
    c.path([f(*AT), f(AT[0] + 1, AT[1])], color=BACK, width=1.8, arrow="->")
    c.text(f(AT[0] + 1.05, AT[1] + 0.0), "push", pos="right", color=BACK)
    c.point(f(1, 1), color="ink", r=2.0, hollow=True)
    g = frame(c, (0, 16), (0, 4), (7.7, 1.0, 12.9, 6.2))
    g.axes("t", "x", "", "", xticks=(0, 4, 8, 12, 16), yticks=(0, 1, 2, 3, 4), over=0.15)
    trace(c, g, [r[0] for r in BEFORE], [r[1] for r in BEFORE], color=GREY, width=1.5)
    trace(c, g, [WHEN + r[0] for r in AFTER], [r[1] for r in AFTER], color=HIDDEN, width=1.5)
    c.path([g(WHEN, AT[0]), g(WHEN, AT[0] + 1)], color=BACK, width=1.8, arrow="->")

"""P4, Chapter 14, fig:osc-seed. The still picture of the moving figure: a hundredth of B at the start."""

from _p4_14 import FORMED, FULL, GREY, frame, helped, page, steepest

from chb.figlib import figure

B0 = 0.01


@figure("p4-14-seed-the-start", size=(FULL, 2.3), kind="graph",
        alt="Four S-curves of the part that has reacted against the time. They start with 0.1, 0.01, 0.001 and 0.0001 of B and have their steepest "
            "moments at 2.1, 4.6, 6.9 and 9.2. The curve for 0.01 is drawn strongly. All four have the same steep part.")
def seed(c):
    page(c, FULL, 2.3)
    f = frame(c, (0, 16), (0, 1), (1.4, 1.0, 12.4, 4.7))
    f.axes("t", "\\text{part that has reacted}", "1/(k\\,a_0)", "", xticks=(0, 4, 8, 12, 16), yticks=(0, 0.5, 1), over=0.2)
    for b in (0.1, 0.01, 0.001, 0.0001):
        mine = b == B0
        f.curve(lambda t, b=b: helped(t, b), 0, 16, color=FORMED if mine else GREY, width=1.9 if mine else 0.9)
        t = steepest(b)
        q = f(t, helped(t, b))
        c.point(q, color=FORMED if mine else GREY, r=2.6)
        c.label((q[0] + 0.12, q[1] - 0.28), {0.1: "0.1", 0.01: "0.01", 0.001: "0.001", 0.0001: "0.0001"}[b], pos="right", gap=2, color=FORMED if mine else GREY)
    c.text((8.4, 1.9), "numbers:", pos="right", gap=0, color="muted")
    c.label((10.0, 1.9), "b_0/a_0", pos="right", gap=0, color="muted")

"""P4, Chapter 2, fig:fad-busy-enzyme. Twice the amount in a full enzyme and in one with much room. Invented numbers."""

from _p4_02 import FULL, HIDDEN, USED, busy, busy_curve, frame, page

from chb.figlib import figure

T1, T2 = busy(10, 100, 5, 10), busy(10, 200, 5, 10)
assert round(T2 / T1, 1) == 2.0


@figure("p4-02-busy-enzyme", size=(FULL, 2.4), kind="graph",
        alt="Two graphs of an amount against hours, each with a start at 100 and at 200 units and a dashed line at 10 units. Left, a full enzyme: "
            "two nearly parallel lines reach 10 units after 10 and after 20 hours. Right, an enzyme with much room: two curves that fall by "
            "halves reach 10 units after 10 and after 13 hours.")
def enzyme(c):
    page(c, FULL, 2.4)
    for x0, full, head in ((1.05, True, "a full enzyme"), (7.9, False, "an enzyme with much room")):
        f = frame(c, (0, 24), (0, 200), (x0, 0.9, x0 + 5.0, 4.9))
        f.axes("t", "\\text{amount}", "h", xticks=range(0, 25, 5), yticks=(0, 50, 100, 150, 200), over=0.3)
        for c0, colour in ((100, USED), (200, HIDDEN)):
            if full:
                pts, end = busy_curve(c0, 5, 10, 24), busy(10, c0, 5, 10)
            else:
                pts, end = [(0.2 * i, c0 * 0.5 ** (0.2 * i / 3)) for i in range(121)], 3 * {100: 3.3219, 200: 4.3219}[c0]
            c.path([f(*p) for p in pts], color=colour, width=1.6, dash="solid" if c0 == 100 else "dashed")
            c.point(f(end, 10), color=colour, r=2.3)
        c.segment(f(0, 10), f(24, 10), color="muted", width=0.5, dash="dashed")
        c.text((x0 + 2.7, 5.65), head, pos="center")

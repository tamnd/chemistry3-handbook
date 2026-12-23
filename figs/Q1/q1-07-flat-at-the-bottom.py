"""Q1, Chapter 7, fig:gue-valley. The energy against the share of one wrong state, for the states 2, 3 and 10 of the box."""

from _q1_07 import GREY, INK, KINETIC, MOST, PLUS, POTENTIAL, frame, np, page, text

from chb.figlib import figure

H = 2.8
E = lambda j, e: 1 + e * e / (1 + e * e) * (j * j - 1)
assert [round(E(j, 0.1) - 1, 3) for j in (2, 3, 10)] == [0.030, 0.079, 0.980]
LINES = ((2, PLUS, "solid"), (3, POTENTIAL, "dashed"), (10, KINETIC, "dash dot"))


@figure("q1-07-flat-at-the-bottom", size=(MOST, H), kind="graph",
        alt="Three valleys of the energy against the share of a wrong state, from minus 0.5 to 0.5. All have their lowest point at 1 for the share zero, and all are flat there. The valley of state 10 is narrow, the one "
            "of state 3 is wider and the one of state 2 is the widest.")
def valley(c):
    page(c, MOST, H)
    f = frame(c, (-0.5, 0.5), (0.8, 3), (1.0, 1.0, 11.0, 6.3))
    f.axes(r"\epsilon", "E/E_1", xticks=[-0.5, -0.25, 0, 0.25, 0.5], yticks=[1, 1.5, 2, 2.5, 3], over=0.25)
    for j, col, dash in LINES:
        xs = [x for x in np.linspace(-0.5, 0.5, 801) if E(j, x) <= 3]
        c.path([f(x, E(j, x)) for x in xs], color=col, width=1.7, dash=dash)
    c.segment(f(-0.5, 1), f(0.5, 1), color=GREY, width=0.7)
    text(c, *f(0.155, 2.75), "state 10", KINETIC, "right", gap=3)
    text(c, *f(0.415, 2.3), "state 3", POTENTIAL, "left", gap=3)
    text(c, *f(0.4, 1.25), "state 2", PLUS, "right", gap=3)
    c.point(f(0, 1), color=INK, r=2.4)
    text(c, *f(-0.02, 0.88), "the right function", INK, "left", gap=0)

"""P4, Chapter 14, fig:osc-count. The still picture of the moving figure: a level of 650 mV through one minute of run 1."""

from _p4_14 import BACK, FORMED, FULL, crossings, dots, frame, page, stretch, trace

from chb.figlib import figure

T, V = stretch(1, 600, 660)
LEVEL = 650
UP = crossings(T, V, LEVEL)
assert len(UP) == 12 and [len(crossings(T, V, h)) for h in (580, 620, 710, 720, 730)] == [0, 12, 12, 4, 0]


@figure("p4-14-count-the-rounds", size=(FULL, 2.5), kind="graph",
        alt="A voltage against the time from 600 to 660 seconds with a level line at 650 millivolts. Twelve numbered dots mark the places where the "
            "curve goes up through the line.")
def count(c):
    page(c, FULL, 2.5)
    f = frame(c, (600, 660), (560, 760), (1.5, 1.0, 12.6, 5.3))
    f.axes("t", "U", "s", "mV", xticks=range(600, 661, 10), yticks=(560, 600, 640, 680, 720, 760), over=0.2)
    trace(c, f, T, V, color=FORMED, width=1.2)
    c.segment(f(600, LEVEL), f(660, LEVEL), color=BACK, width=1.1)
    dots(c, f, UP, [LEVEL] * 12, BACK, r=2.2)
    for i, t in enumerate(UP):
        c.text(f(t + 0.3, 745), str(i + 1), pos="center", color=BACK)

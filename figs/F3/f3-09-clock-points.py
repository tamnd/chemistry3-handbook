"""F3, Chapter 9, fig:fit-clock-points. Five amounts of vitamin C and the time until the blue comes, two runs each."""

from _f3_09 import MEANS, MG, READ, TIMES, dots, frame

from chb.figlib import WIDE, figure


@figure("f3-09-clock-points", size=(WIDE, 2.7), kind="graph",
        alt="A graph of the time until the mixture turns blue, from 0 to 250 seconds, against the vitamin C in it, from 0 to "
            "180 milligrams. Five filled dots rise from 46 seconds at 42 milligrams to 227 seconds at 167. Two small "
            "rings at each amount show the two runs. They are close together on the left and 33 seconds apart on the right.")
def clock_points(c):
    f = frame(c, (0, 180), (0, 250), (0, 0, 9.6, 5.2), x="m", y="t", xunit="mg", yunit="s",
              xticks=(0, 40, 80, 120, 160), yticks=(0, 50, 100, 150, 200, 250))
    for x, pair in zip(MG, TIMES, strict=True):
        f.c.segment(f(x, min(pair)), f(x, max(pair)), color="muted", width=0.6)
        for t in pair:
            f.point(x, t, color=READ, r=1.7, hollow=True)
    dots(f, MG, MEANS)

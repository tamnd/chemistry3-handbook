"""P4, Chapter 3, fig:hon-error-through-a-log. A band of 4 mmHg round the curve of run 26, before and after the logarithm."""

from _p4_03 import FULL, HIDDEN, NOTE2, USED, frame, left, math, np, page, tint

from chb.figlib import FILL, figure

C0, K = NOTE2.b
E = 4.0                                                # mmHg, four times what the gauge deserves
assert round(E / left(38, C0, K), 1) == 0.4


@figure("p4-03-error-through-a-log", size=(FULL, 2.35), kind="graph",
        alt="Left, a curve that falls from 340 to 10 mmHg in 38 minutes, with a narrow band of the same width everywhere. Right, the "
            "logarithm of the same curve is a line that falls, and its band opens from a hair at the start to a wide mouth at the end.")
def trumpet(c):
    page(c, FULL, 2.35)
    ts = np.linspace(0, 38, 120)
    for box, yr, g, name, unit, yt in (((1.05, 0.95, 5.6, 5.2), (0, 350), lambda y: y, "c", "mmHg", (0, 100, 200, 300)),
                                       ((8.05, 0.95, 12.6, 5.2), (1.5, 6), math.log, "\\ln c", "", (2, 3, 4, 5, 6))):
        f = frame(c, (0, 40), yr, box)
        f.axes("t", name, "min", unit, xticks=(0, 10, 20, 30, 40), yticks=yt, over=0.2)
        up = [f(t, g(left(t, C0, K) + E)) for t in ts]
        down = [f(t, g(left(t, C0, K) - E)) for t in ts]
        c.path([tuple(p) for p in up + down[::-1]], closed=True, color=HIDDEN, width=0.5, fill=tint(HIDDEN, 0.65), layer=FILL)
        f.curve(lambda t, g=g: g(left(t, C0, K)), 0, 38, color=USED)
    c.arrow((6.35, 3.2), (7.05, 3.2), width=1.3)
    c.label((6.7, 3.6), "\\ln", pos="center")

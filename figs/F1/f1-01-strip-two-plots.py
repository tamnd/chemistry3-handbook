"""F1, Chapter 1, fig:uni-strip-two-plots. The simulated run of the strip, x against t and x squared against t."""

from _f1_01 import NUMBER, WHOLE
from _f1_01b import RUN, climb_time, front

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SLOPE = sum(x * x * t for x, t in RUN.items()) / sum(t * t for t in RUN.values())
assert round(SLOPE, 1) == 12.6
assert [round(x * x / t, 1) for x, t in RUN.items()] == [16.7, 13.8, 13.4, 13.3, 12.8, 12.3]
assert all(abs(t - climb_time(x)) <= 1.4 for x, t in RUN.items())


@figure("f1-01-strip-two-plots", size=(FULL, 2.5), panels=2, kind="graph",
        alt="Two graphs of the same six points. In the first the height is plotted against the time from 0 to 300 seconds, and the curve bends "
            "over. In the second the square of the height is plotted against the time, and the points lie near a straight line through zero.")
def two_plots(left, right):
    left.fixed = right.fixed = 1.0
    f = ph.Frame(left, (0, 320), (0, 70), box=(0, 0, 4.9, 3.9))
    f.axes("", "", xticks=[0, 100, 200, 300], yticks=[0, 20, 40, 60])
    left.text((0.15, 4.35), r"$x/\mathrm{mm}$", pos="right", gap=0)
    left.text((4.9, -0.85), r"$t/\mathrm{s}$", pos="left", gap=0)
    left.path([f(0, 0)] + [f(t, front(t)) for t in [0.5 * k * k for k in range(1, 25)] + [310]], color="muted", width=1.2)
    for x, t in RUN.items():
        left.circle(f(t, x), 0.1, fill=NUMBER, color="none")
    f = ph.Frame(right, (0, 320), (0, 4200), box=(0, 0, 4.9, 3.9))
    f.axes("", "", xticks=[0, 100, 200, 300], yticks=[0, 1000, 2000, 3000, 4000])
    right.text((0.15, 4.35), r"$x^2/\mathrm{mm^2}$", pos="right", gap=0)
    right.text((4.9, -0.85), r"$t/\mathrm{s}$", pos="left", gap=0)
    right.segment(f(0, 0), f(315, SLOPE * 315), color=WHOLE, width=1.3)
    for x, t in RUN.items():
        right.circle(f(t, x * x), 0.1, fill=NUMBER, color="none")
    right.text(f(190, 1350), r"$12.6\ \mathrm{mm^2/s}$", pos="right", gap=0, color=WHOLE)

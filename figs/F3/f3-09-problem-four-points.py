"""F3, Chapter 9, fig:fit-problem-four-points. Four made-up points: minutes on a heater and the rise of the temperature."""

from _f3_09 import dots, fit, frame, near

from chb.figlib import WIDE, figure

X, Y = [1, 2, 4, 5], [3, 4, 9, 10]
F = fit(X, Y)
assert F.b == 1.9 and near(F.a, 0.8, 9) and near(F.u, 0.67, 2) and near(F.ub, 0.21, 2)
assert [round(d, 9) for d in F.d] == [0.3, -0.6, 0.6, -0.3]


@figure("f3-09-problem-four-points", size=(WIDE, 2.5), kind="graph",
        alt="Four points on squared paper: 3 degrees after 1 minute, 4 after 2 minutes, 9 after 4 minutes and 10 after 5 minutes. "
            "No line is drawn.")
def four_points(c):
    f = frame(c, (0, 6), (0, 12), (0, 0, 7.2, 4.8), x="t", y=r"\Delta T", xunit="min", yunit="°C", xticks=(0, 1, 2, 3, 4, 5, 6),
              yticks=(0, 2, 4, 6, 8, 10, 12))
    dots(f, X, Y, r=2.8)

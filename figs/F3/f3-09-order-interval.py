"""F3, Chapter 9, fig:fit-order-interval. The five points of the order in iodide with the lines of the interval 1.8 to 2.8."""

from _f3_09 import LINE, READ, dots, fit, frame, near, straight, tint

from chb.figlib import WIDE, figure

X, Y = [1.252, 1.648, 1.927, 2.316, 2.587], [-0.329, 0.214, 1.004, 1.865, 2.706]     # P2, Chapter 6, ex:fas-order-iodine
F = fit(X, Y)
T95 = 3.182
LOW, HIGH = F.b - T95 * F.ub, F.b + T95 * F.ub
assert near(F.b, 2.30, 2) and near(LOW, 1.8, 1) and near(HIGH, 2.8, 1) and READ


@figure("f3-09-order-interval", size=(WIDE, 2.7), kind="graph",
        alt="Five points that rise, with their best line of slope 2.30. A shaded wedge through the mean point holds all "
            "slopes from 1.8 to 2.8. A dashed line of slope 2 lies inside the wedge.")
def order_interval(c):
    f = frame(c, (1.0, 2.8), (-1, 3.5), (0, 0, 8.0, 5.4), x="x", y="y", xticks=(1.0, 1.5, 2.0, 2.5), yticks=(-1, 0, 1, 2, 3))
    def at(b, x):
        return F.ym + b * (x - F.xm)
    for x in (1.1, 2.72):
        c.polygon([f(F.xm, F.ym), f(x, at(LOW, x)), f(x, at(HIGH, x))], fill=tint(LINE, 0.75), color=tint(LINE, 0.75), width=0.2)
    straight(f, F.a, F.b, 1.1, 2.72)
    straight(f, at(2, 0), 2, 1.1, 2.72, color="ink", width=0.9, dash="dashed")
    dots(f, X, Y)
    c.label(f(2.72, at(HIGH, 2.72)), "2.8", pos="right", color=LINE)
    c.label(f(2.72, at(LOW, 2.72)), "1.8", pos="right", color=LINE)

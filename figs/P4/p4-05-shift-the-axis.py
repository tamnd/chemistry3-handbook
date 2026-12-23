"""P4, Chapter 5, fig:war-shift-the-axis. One line, with the axis at 1/T = 0 and with the axis in the middle of the points."""

from _p4_05 import FULL, INK, LINE, N2O5, READY, area, dots, frame, math, np, page, text

from chb.figlib import figure

H = 3.0
XM = N2O5.xm * 1e3
UA, UM = float(N2O5.u(0)), float(N2O5.u(N2O5.xm))
assert f"{math.exp(UA):.2f}" == "1.48" and f"{100 * UM:.0f}" == "2"


def panel(c, box, xr, yr, k, xt, yt, over):
    f = frame(c, xr, yr, box)
    f.axes("1000/T", r"\ln k", r"\mathrm{K}^{-1}", "", xticks=xt, yticks=yt, over=over)
    x = np.linspace(xr[0], xr[1] * (0.985 if xr[0] == 0 else 1), 40)
    m, u = np.array([N2O5.ln(v / 1e3) for v in x]), k * N2O5.u(x / 1e3)
    area(c, f, [*zip(x, m + u, strict=True), *zip(x[::-1], (m - u)[::-1], strict=True)], LINE, 0.72)
    c.segment(f(x[0], m[0]), f(x[-1], m[-1]), color=LINE, width=1.2)
    dots(c, f, N2O5.x * 1e3, N2O5.y, INK, 1.8)
    return f


@figure("p4-05-shift-the-axis", size=(FULL, H), kind="graph",
        alt="Two graphs of the same five points and the same line. Left, the axis from 0: the height at the left edge is marked, uncertain by a factor of 1.48. "
            "Right, only the range of the points, with an axis at their middle, 3.149: the height there is marked, uncertain by 2 percent.")
def shift(c):
    page(c, FULL, H)
    f = panel(c, (0.9, 0.95, 5.2, 5.6), (0, 3.8), (-14, 35), 2.5, (0, 1, 2, 3), (-10, 0, 10, 20, 30), 0.2)
    c.circle(f(0, N2O5.fit.intercept), 0.12, n=30, color=READY, fill="white", width=1.2)
    text(c, 1.55, 7.1, r"the height at $1/T = 0$:", READY, "right", gap=0)
    text(c, 1.55, 6.62, "uncertain by a factor of 1.48", READY, "right", gap=0)
    g = panel(c, (8.2, 0.95, 12.1, 5.6), (2.93, 3.38), (-10.8, -4.9), 1, (3.0, 3.1, 3.2, 3.3), (-10, -8, -6), 0.2)
    c.segment(g(XM, -10.8), g(XM, -4.9), color=READY, width=1.1)
    c.circle(g(XM, N2O5.ym), 0.12, n=30, color=READY, fill="white", width=1.2)
    text(c, 8.85, 7.1, "the height in the middle:", READY, "right", gap=0)
    text(c, 8.85, 6.62, r"uncertain by 2\,\%", READY, "right", gap=0)

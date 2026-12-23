"""P4, Chapter 5, fig:war-long-lever. The five constants of 1921 and the long way to 1/T = 0, where the factor A is read."""

from _p4_05 import FULL, INK, LINE, N2O5, READY, WARM, area, dots, frame, np, page, text

from chb.figlib import figure

H = 3.2
X = np.linspace(0, 3.7, 38)
MID, U = np.array([N2O5.ln(x / 1e3) for x in X]), N2O5.u(X / 1e3)
assert f"{N2O5.xm * 1e3:.3f}" == "3.149" and round(N2O5.xm / (N2O5.x.max() - N2O5.x.min())) == 8
K = 2.5                                                    # the band is drawn 2.5 times the standard uncertainty wide


@figure("p4-05-long-lever", size=(FULL, H), kind="graph",
        alt="The logarithm of the constant against 1/T from 0 to 3.7 per 1000 kelvin. Five points stand together in a small box at the far right, between 2.96 and 3.35. "
            "The line runs from them up to the left edge at 31.5. The band around it is thin at the points and wide at the left edge.")
def lever(c):
    page(c, FULL, H)
    f = frame(c, (0, 3.8), (-18, 36), (1.2, 0.95, 11.4, 7.3))
    f.axes("1000/T", r"\ln k", r"\mathrm{K}^{-1}", "", xticks=(0, 1, 2, 3), yticks=(-10, 0, 10, 20, 30), over=0.25)
    area(c, f, [*zip(X, MID + K * U, strict=True), *zip(X[::-1], (MID - K * U)[::-1], strict=True)], LINE, 0.72)
    c.segment(f(X[0], MID[0]), f(X[-1], MID[-1]), color=LINE, width=1.3)
    dots(c, f, N2O5.x * 1e3, N2O5.y, INK, 1.9)
    x0, x1, y0, y1 = 2.85, 3.46, -12.8, -2.6
    c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], color=WARM, width=1.0)
    text(c, *f(x0, -9.5), "all that was measured", WARM, "left", gap=5)
    c.circle(f(0, MID[0]), 0.11, n=30, color=READY, fill="white", width=1.2)
    text(c, *f(0.0, MID[0]), r"here $\ln A$ is read: 31.5", READY, "right", gap=22)
    y = -15.6
    c.arrow(f(N2O5.xm * 1e3, y), f(0.02, y), color="muted")
    text(c, *f(1.55, y), "eight times the width of the points", "muted", "above", gap=2, size="footnotesize")
    c.segment(f(N2O5.xm * 1e3, y - 1), f(N2O5.xm * 1e3, y + 1), color="muted", width=0.7)

"""P4, Chapter 5, fig:war-lever. The still picture of interactive/lever-in-your-hand: the line tilted by 3 kJ/mol about its middle."""

from _p4_05 import FULL, INK, LINE, N2O5, READY, R, dots, frame, math, page, text

from chb.figlib import figure

H, TILT = 3.0, 3.0
XM = N2O5.xm * 1e3
B2 = N2O5.ym + (N2O5.e + TILT) * 1e6 / R / 1e3 * N2O5.xm
FAC = math.exp(B2 - N2O5.fit.intercept)
END = math.exp(TILT * 1e3 / R * (N2O5.x.max() - N2O5.xm))
assert f"{FAC:.1f}" == "3.1" and f"{100 * (END - 1):.0f}" == "8"


@figure("p4-05-lever-in-your-hand", size=(FULL, H), kind="graph",
        alt="Left, the five points at the right end of a long axis, with the fitted line and a steeper one through their middle; at the left edge the steeper one lies higher. "
            "Right, two statements: at the points 8 percent, at the edge a factor of 3.1.")
def hand(c):
    page(c, FULL, H)
    f = frame(c, (0, 3.8), (-14, 36), (0.9, 0.95, 8.0, 6.9))
    f.axes("1000/T", r"\ln k", r"\mathrm{K}^{-1}", "", xticks=(0, 1, 2, 3), yticks=(-10, 0, 10, 20, 30), over=0.2)
    for e, col, w, d in ((N2O5.e, LINE, 1.1, "dashed"), (N2O5.e + TILT, READY, 1.4, None)):
        y = lambda x, e=e: N2O5.ym - e * 1e3 / R * (x / 1e3 - N2O5.xm)             # noqa: E731
        c.path([f(0, y(0)), f(3.6, y(3.6))], color=col, width=w, **({"dash": d} if d else {}))
    dots(c, f, N2O5.x * 1e3, N2O5.y, INK, 1.8)
    c.circle(f(XM, N2O5.ym), 0.16, n=30, color=READY, width=1.0)
    text(c, 1.75, 6.55, r"$E_\mathrm{a}$ larger by 3 kJ/mol", READY, "right", gap=0)
    x = 9.5
    for y, a, b, col in ((5.6, "at the outer points", r"up to 8\,\% off", INK), (3.7, "at the left edge", r"$A$ is 3.1 times as large", READY)):
        text(c, x, y, a, "muted", "right", gap=0, size="footnotesize")
        text(c, x, y - 0.55, b, col, "right", gap=0)

"""P4, Chapter 3, fig:hon-one-value. Three runs at 45 °C joined in two ways."""

from _p4_03 import BACK, FORWARD, FULL, USED, frame, math, np, page, tint

from chb.figlib import FILL, figure

K = np.array([0.0309, 0.0293, 0.0294]) * 1e3
M, U = float(K.mean()), float(K.std(ddof=1)) / math.sqrt(3)
THIN = 0.003 * M / math.sqrt(3)
assert f"{M:.1f} {U:.2f} {THIN:.2f}" == "29.9 0.52 0.05"
assert all(abs(k - M) > THIN + 0.003 * k for k in K)


@figure("p4-03-one-value", size=(FULL, 2.2), kind="graph",
        alt="Two plots of three runs at 45 °C, 30.9, 29.3 and 29.4 in units of 0.001 per minute, with bars of 0.3 percent. Left, a thin red band at 29.9 "
            "that no run touches. Right, a green band from 29.3 to 30.4 that lies among the runs.")
def joined(c):
    page(c, FULL, 2.2)
    for i, (u, colour, name) in enumerate(((THIN, BACK, "with the bars of the program"), (U, FORWARD, "with the scatter between runs"))):
        x0 = 1.05 + 6.7 * i
        f = frame(c, (0, 4), (28.6, 31.6), (x0, 0.85, x0 + 5.0, 4.35))
        f.axes("", "10^3\\,k", "", "1/min", xticks=(1, 2, 3), yticks=(29, 30, 31), over=0.2, grid=False)
        c.path([f(0, M - u), f(4, M - u), f(4, M + u), f(0, M + u)], closed=True, color=None, fill=tint(colour, 0.6), layer=FILL)
        c.segment(f(0, M), f(4, M), color=colour, width=0.9)
        f.errorbars((1, 2, 3), K, yerr=0.003 * K, color=USED, r=2.0)
        c.text((x0 - 0.3, 5.3), name, pos="right", gap=0, color=colour)
        c.text((x0 + 2.5, 0.12), "run", pos="center")

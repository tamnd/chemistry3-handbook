"""P4, Chapter 10, fig:whl-law-and-points. The rate in series 1 from two readings each, the law, and the free rate."""

from _p4_10 import BACK, FORWARD, FULL, SERIES, USED, dots, frame, free, law, lines, np, page

from chb.figlib import figure

A, B, T, X = SERIES[1]
TS, XS = law(A, B)
FREE = np.array([1000 * free(A, B, x) for x in XS])
RATE = np.array([1000 * free(A, B, x) / (1 + x / (5 * (B - x))) for x in XS])
T0, X0 = np.concatenate([[0], T]), np.concatenate([[0], X])
MID, V = (T0[1:] + T0[:-1]) / 2, 1000 * np.diff(X0) / np.diff(T0)
PART = [v / (1000 * free(A, B, (p + q) / 2)) for v, p, q in zip(V, X0[1:], X0[:-1], strict=True)]
assert [round(p, 2) for p in PART] == [0.99, 0.83, 0.84, 0.92, 0.71, 0.66, 0.61, 0.45]


@figure("p4-10-law-and-points", size=(FULL, 2.8), kind="graph",
        alt="The rate, one thousand times x per minute, against the time in series 1. Eight points fall from 4.6 to 0.5. The full line of the law "
            "goes from 5.2 at the start through the points. The dashed line without the brake starts at the same place and stays above, about "
            "twice as high at the end.")
def rate(c):
    page(c, FULL, 2.8)
    f = frame(c, (0, 150), (0, 6), (0.85, 0.95, 10.4, 6.1))
    f.axes("t", "1000\\,\\mathrm{d}x/\\mathrm{d}t\\ \\text{(1/min)}", "min", "", xticks=range(0, 151, 30), yticks=range(0, 7, 2), over=0.25)
    f.curve((TS, FREE), color=BACK, dash="dashed")
    f.curve((TS, RATE), color=FORWARD)
    dots(c, f, MID, V, USED, r=2.2)
    lines(c, f(150, 0)[0] + 0.15, f(0, float(FREE[-1]))[1] + 0.2, "without", "the brake", color=BACK, pos="right")
    lines(c, f(10, 0)[0], f(0, 1.35)[1], "the law", color=FORWARD, pos="right")

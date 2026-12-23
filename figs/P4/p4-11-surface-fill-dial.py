"""P4, Chapter 11, fig:hel-surface-fill-dial. The share of the full places on logarithmic axes. The slope is the order."""

from _p4_11 import FORWARD, FULL, HIDDEN, frame, full, math, page

from chb.figlib import figure

LG = math.log10
f0 = lambda x: LG(full(10 ** x))
order = lambda x: (f0(x + 1e-4) - f0(x - 1e-4)) / 2e-4
SHOWN = ((-1.5, 0.97), (0, 0.5), (1.5, 0.03))
assert all(round(order(x), 2) == n for x, n in SHOWN) and all(abs(order(x) - 1 + full(10 ** x)) < 1e-4 for x, _ in SHOWN)


@figure("p4-11-surface-fill-dial", size=(FULL, 2.8), kind="graph",
        alt="The share of the full places against K times p, both in powers of ten. The line rises with the slope one on the left, bends round 1 and "
            "is flat on the right. Three short straight lines show the slope at three points: 0.97, 0.5 and 0.03.")
def dial(c):
    page(c, FULL, 2.8)
    f = frame(c, (-2, 2), (-2, 0.4), (1.5, 1.05, 11.9, 6.0))
    f.axes("Kp", "\\theta", "", "", xticks=range(-2, 3), yticks=(-2, -1, 0), over=0.3, xticklabels=["0.01", "0.1", "1", "10", "100"],
           yticklabels=["0.01", "0.1", "1"])
    f.curve(f0, -2, 2, color=FORWARD, width=2.0, n=300)
    for (x, n), pos in zip(SHOWN, ("below right", "below right", "below"), strict=True):
        m = order(x)
        c.segment(f(x - 0.42, f0(x) - 0.42 * m), f(x + 0.42, f0(x) + 0.42 * m), color=HIDDEN, width=1.4)
        c.point(f(x, f0(x)), color="ink", r=2.2)
        c.text(f(x, f0(x)), f"order {n:g}", pos=pos, gap=7 if x > -1 else 4, color=HIDDEN)

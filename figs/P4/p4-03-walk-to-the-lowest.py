"""P4, Chapter 3, fig:hon-walk-to-the-lowest. The still picture of interactive/walk-to-the-lowest: k 0.080, c0 330."""

from _p4_03 import BACK, C26, FORWARD, FULL, HIDDEN, T26, dots, frame, left, page, ring, tint

from chb.figlib import FILL, figure

K, C0 = 0.080, 330.0
Q = float(((C26 - left(T26, C0, K)) ** 2).sum())
assert round(Q) == 1557


@figure("p4-03-walk-to-the-lowest", size=(FULL, 2.4), kind="graph",
        alt="Left, the dots of run 26 and a curve with k 0.080 and c0 330 that runs above them, with red gaps between. Right, the map of k and c0 "
            "with lines of equal Q; a dot marks the pair of the curve, down to the left of the lowest place, and Q is 1557.")
def walk(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 40), (0, 350), (1.1, 0.95, 5.9, 5.2))
    f.axes("t", "c", "min", "mmHg", xticks=(0, 10, 20, 30, 40), yticks=(0, 100, 200, 300), over=0.2)
    f.curve(lambda t: float(left(t, C0, K)), 0, 39, color=HIDDEN)
    for t, y in zip(T26, C26, strict=True):
        c.segment(f(t, y), f(t, float(left(t, C0, K))), color=BACK, width=1.6)
    dots(c, f, T26, C26, r=1.5)
    g = frame(c, (0.07, 0.11), (310, 370), (8.4, 0.95, 12.1, 5.2))
    g.axes("k", "c_0", "1/min", "", xticks=(0.08, 0.09, 0.10), yticks=(320, 340, 360), over=0.2, xticklabels=("0.08", "0.09", "0.10"))
    for level, shade in ((500, 0.86), (150, 0.7), (30, 0.45)):
        c.path([tuple(g(*p)) for p in ring(T26, C26, level, 0.07, 0.12)], closed=True, color=HIDDEN, width=0.6, fill=tint(HIDDEN, shade),
               layer=FILL)
    g.point(K, C0, color=FORWARD, r=2.8)
    c.label(g(0.0712, 352), f"Q = {Q:.0f}", pos="right", gap=0, color=FORWARD)

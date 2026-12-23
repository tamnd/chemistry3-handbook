"""P4, Chapter 11, fig:hel-product-that-stays. Nitrous oxide on platinum at 741 °C: six points and two lines (hinshelwood1929, page 208)."""

from _p4_11 import FORWARD, FULL, OLD, USED, dots, frame, math, np, page

from chb.figlib import figure

A, X, T = 95, (10, 20, 30, 40, 50, 60), (315, 750, 1400, 2250, 3450, 5150)
K, B = 4.15e-4, 0.0326
one = lambda x: 315 * math.log(A / (A - x)) / math.log(A / (A - 10))
law = lambda x: ((1 + A * B) * math.log(A / (A - x)) - B * x) / K
assert abs(one(60) - 2830) < 5 and all(abs(law(x) / t - 1) < 0.045 for x, t in zip(X, T, strict=True))


@figure("p4-11-product-that-stays", size=(FULL, 2.7), kind="graph",
        alt="The pressure of nitrous oxide that is gone against the time, up to 6,000 seconds. Six points rise and get flatter. A full line goes "
            "through them. A dashed line with the order one leaves the points after the first and is far higher: 60 millimetres after 2,830 "
            "seconds, and the points need 5,150.")
def brake(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 6000), (0, 80), (1.2, 1.05, 11.3, 5.9))
    f.axes("t", "x", "s", "mm", xticks=range(0, 6001, 2000), yticks=range(0, 81, 20), over=0.3,
           xticklabels=["0", "2,000", "4,000", "6,000"])
    g = np.linspace(0, 80, 300)
    t1, t2 = np.array([one(x) for x in g]), np.array([law(x) for x in g])
    f.curve((t1[t1 <= 5000], g[t1 <= 5000]), color=OLD, dash="dashed")
    f.curve((t2[t2 <= 6000], g[t2 <= 6000]), color=FORWARD)
    dots(c, f, T, X, USED, 2.0)
    c.text(f(1900, 66), "order one", pos="left", gap=0, color=OLD)
    c.text(f(4100, 34), "with the product", pos="right", gap=0, color=FORWARD)
    c.text(f(4100, 27), "on the places", pos="right", gap=0, color=FORWARD)

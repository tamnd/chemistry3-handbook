"""I2, Chapter 10, fig:stb-cut. Five cuts through the curves of nickel(II) with ammonia. Each column adds to 100 percent."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, HUE, Frame, mean, shares

from chb.figlib import FULL, figure, tint

H = 3.0
CUTS = (0.001, 0.0032, 0.010, 0.032, 0.10)


@figure("i2-10-cut-through-the-curves", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five columns of 100 percent, each cut into the shares of the ions with 0 to 6 ammonia. In the first column the ions with 0 and 1 "
            "ammonia are common, in the last those with 3, 4 and 5.")
def cut(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 13.0, 6.6, (0.5, 5.5), (0, 100))
    f.axes([1, 2, 3, 4, 5], [0, 25, 50, 75, 100], xname="free ammonia in mol/L", yname="share in percent", xl=["0.001", "0.0032", "0.010", "0.032", "0.10"])
    for k, free in enumerate(CUTS, 1):
        part, low = shares(AMMONIA["Ni"], free), 0.0
        assert (2 if k == 1 else 3) <= sum(p > 0.1 for p in part) <= 4, part
        p, q = f.x(k - 0.34), f.x(k + 0.34)
        for n, v in enumerate(part):
            a, b = f.y(low), f.y(low + 100 * v)
            low += 100 * v
            if v > 0.004:
                c.polygon([(p, a), (q, a), (q, b), (p, b)], fill=tint(HUE[n], 0.72), color=HUE[n], width=0.8)
            if v > 0.055:
                c.label(((p + q) / 2, (a + b) / 2), rf"\mathbf{{{n}}}", pos="center", gap=0, color=HUE[n])
        assert abs(low - 100) < 1e-6 and mean(AMMONIA["Ni"], free) > 0
    c.text((1.5, 0.28), STRUT + "number in the column: ammonia on the ion", pos="right", gap=0, color="mutedtext")

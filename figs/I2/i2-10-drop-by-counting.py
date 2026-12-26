"""I2, Chapter 10, fig:stb-drop. The falls of log K from step to step for nickel(II) with ammonia, with the part that counting six equal
places gives: log[(7-n)(n+1)/(n(6-n))]."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, Frame, counted, drops

from chb.figlib import FULL, figure, tint

H = 2.5
BLUE = "#1D4ED8"


@figure("i2-10-drop-by-counting", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five bars for the falls of log K: 0.56, 0.51, 0.54, 0.44 and 0.72. The dark lower part, from counting, is 0.38, 0.27, 0.25, 0.27 and "
            "0.38 high.")
def fall(c):
    page(c, FULL, H)
    whole, part = drops(AMMONIA["Ni"]), counted(6)
    assert [round(v, 2) for v in part] == [0.38, 0.27, 0.25, 0.27, 0.38] and all(a > b for a, b in zip(whole, part))
    f = Frame(c, 1.5, 0.95, 9.7, 5.55, (0.4, 5.6), (0, 0.8))
    f.axes([1, 2, 3, 4, 5], [0, 0.2, 0.4, 0.6, 0.8], xl=[rf"{k} \to {k + 1}" for k in range(1, 6)], yl=["0", "0.2", "0.4", "0.6", "0.8"])
    c.label((1.5, 5.95), r"\log K_n - \log K_{n+1}", pos="right", gap=0)
    c.text((9.7, 0.25), STRUT + "from step to step", pos="left", gap=0)
    for k, (a, b) in enumerate(zip(whole, part), 1):
        p, q = f.x(k - 0.3), f.x(k + 0.3)
        c.polygon([(p, f.low), (q, f.low), (q, f.y(b)), (p, f.y(b))], fill=BLUE, color=BLUE, width=0.8)
        c.polygon([(p, f.y(b)), (q, f.y(b)), (q, f.y(a)), (p, f.y(a))], fill=tint(BLUE, 0.75), color=BLUE, width=0.8)
        c.label(((p + q) / 2, f.y(b / 2)), f"{b:.2f}", pos="center", gap=0, color="white", size="footnotesize", tick=True)
        c.label(((p + q) / 2, f.y(a) + 0.22), f"{a:.2f}" if k > 1 else "0.56", pos="center", gap=0, size="footnotesize", tick=True)
    for y, hue, t in ((4.1, tint(BLUE, 0.75), "left for chemistry"), (3.2, BLUE, "counting")):
        c.polygon([(10.1, y - 0.18), (10.5, y - 0.18), (10.5, y + 0.18), (10.1, y + 0.18)], fill=hue, color=BLUE, width=0.8)
        c.text((10.65, y), STRUT + t, pos="right", gap=0)

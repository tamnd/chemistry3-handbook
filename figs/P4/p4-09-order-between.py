"""P4, Chapter 9, fig:alo-order-between. The order of the opening against the pressure, from two to one."""

from _p4_09 import CURVE, FULL, SIMPLE, SMALL, frame, math, order, page, powers, simple, text

from chb.figlib import figure

H = 2.7


@figure("p4-09-order-between", size=(FULL, H), kind="graph",
        alt="The order of the opening against the pressure on powers of ten. It falls from two at low pressure to one at high pressure. Four dots on the thick curve: 1.79 at 100 pascals, 1.54 at 1000, 1.40 at "
            "ten thousand and 1.16 at one hundred thousand. The thin curve of Lindemann falls faster.")
def between(c):
    page(c, FULL, H)
    f = frame(c, (0, 8), (0.9, 2.1), (1.5, 0.95, 10.4, 5.9))
    xt, xl = powers(0, 8, 2)
    f.axes("p", r"\mathrm{order}", r"\mathrm{Pa}", "", xticks=xt, xticklabels=xl, yticks=(1, 1.5, 2), yticklabels=("1", "1.5", "2"), over=0.3)
    f.curve(lambda p: order(10 ** p, f=simple), 0, 8, color=SIMPLE, width=1.0)
    f.curve(lambda p: order(10 ** p), 0, 8, color=CURVE, width=2.4)
    for p in (2, 3, 4, 5):
        y = order(10 ** p)
        c.circle(f(p, y), 0.09, n=30, color=CURVE, fill=CURVE)
        text(c, *f(p, y), f"{y:.2f}", CURVE, "above right" if p > 3 else "below left", gap=3, size=SMALL)
    text(c, *f(5.55, 1.3), "recommended", CURVE, "right", gap=0, size=SMALL)
    text(c, *f(3.55, 1.08), "Lindemann", SIMPLE, "left", gap=0, size=SMALL)
    assert math

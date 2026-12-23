"""P4, Chapter 15, fig:clo-order-slides. The two orders against x, on a logarithmic axis."""

from _p4_15 import FORMED, FULL, GREY, UNDER, USED, frame, lines, math, page, share, tint

from chb.figlib import figure


@figure("p4-15-order-that-slides",
        size=(FULL, 2.35),
        aspect="auto",
        kind="graph",
        alt="A graph of two orders against x, from 0.01 to 100 on a logarithmic axis. The order in peroxide goes from 1 down to 0, "
        "the order in iodide from 1 up to 2. At x = 1 they are one half and one and a half. The part from x = 1/9 to x = 9 is "
        "shaded: there most of the change takes place.")
def order_that_slides(c):
    page(c, FULL, 2.35)
    f = frame(c, (-2, 2), (0, 2), (1.3, 1.2, 10.0, 5.2))
    w = math.log10(9)
    c.path([f(-w, 0), f(w, 0), f(w, 2), f(-w, 2)], closed=True, color=None, fill=tint(GREY, 0.88), layer=UNDER)
    f.axes("x", "\\text{order}", "", "", xticks=range(-2, 3), yticks=(0, 0.5, 1, 1.5, 2), xticklabels=["0.01", "0.1", "1", "10", "100"])
    f.curve(lambda u: 2 - share(10**u), -2, 2, color=FORMED, width=2.0)
    f.curve(lambda u: share(10**u), -2, 2, color=USED, width=2.0)
    c.point(f(0, 1.5), color=FORMED, r=2.2)
    c.point(f(0, 0.5), color=USED, r=2.2)
    c.text(f(1.95, 1.75), "in iodide", pos="left", gap=0, color=FORMED)
    c.text(f(1.95, 0.25), "in peroxide", pos="left", gap=0, color=USED)
    c.text(f(0, 1.0), "sum = 2", pos="center", color="muted")
    lines(c, 10.75, 4.2, "grey: from 1/9", "to 9. There the", "order goes from", "0.9 to 0.1.", color="muted", step=0.5)

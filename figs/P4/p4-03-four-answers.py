"""P4, Chapter 3, fig:hon-four-answers. The four constants with their bars, and the value of the chapter for this run."""

from _p4_03 import BACK, FORWARD, FULL, GREY, HIDDEN, K1, K2, K3, K4, RUN, U1, U2, U3, U4, URUN, USED, bar, frame, page, tint

from chb.figlib import FILL, figure

ROWS = ((K1, U1, "1  line of logarithms", USED), (K2, U2, "2  curve, end given", FORWARD), (K3, U3, "3  curve, end free", HIDDEN),
        (K4, U4, "4  line, raw pressure", BACK))
for _a, _b in zip(ROWS, ROWS[1:], strict=False):
    assert _a[0] + _a[1] < _b[0] - _b[1]


@figure("p4-03-four-answers", size=(FULL, 1.95), kind="graph",
        alt="Four rows with a dot and a bar for k in units of one per minute. Note 1 at 0.0900, note 2 at 0.0914, note 3 at 0.0923, note 4 at "
            "0.0973. No bar touches another one. A grey band goes from 0.0910 to 0.0922.")
def four(c):
    page(c, FULL, 1.95)
    f = frame(c, (0.088, 0.099), (0, 4), (4.3, 0.95, 12.3, 4.45))
    c.path([f(RUN - URUN, 0), f(RUN + URUN, 0), f(RUN + URUN, 4), f(RUN - URUN, 4)], closed=True, color=None, fill=tint(GREY, 0.75), layer=FILL)
    f.axes("k", "", "1/min", xticks=(0.088, 0.090, 0.092, 0.094, 0.096, 0.098), yticks=(), over=0.2,
           xticklabels=("0.088", "0.090", "0.092", "0.094", "0.096", "0.098"))
    for i, (k, u, how, colour) in enumerate(ROWS):
        y = 3.5 - i
        c.text((0.15, f(0.09, y)[1]), how, pos="right", gap=0, color=colour)
        bar(c, f, k, y, u, color=colour, r=2.4, width=1.4)
    c.text(f(RUN, 4.28), "where the chapter ends up", pos="right", gap=0, color="muted")

"""P6, Chapter 2, fig:bol-two-numbers. The first two levels of CN against the temperature."""

from _p6_02 import FACTOR, FULL, MARK, MEASURED, exp, page, pl, words

from chb.figlib import figure


@figure("p6-02-two-lines-one-temperature", size=(FULL, 2.7), kind="graph",
        alt="A curve of the ratio against the temperature from 0 to 6 K. It leaves zero near 1 K and rises to 1.2 "
            "at 6 K. From 0.425 on the upright axis a dashed line goes to the curve and then down to 2.79 K.")
def f(c):
    page(c, FULL, 2.7)
    def ratio(t):
        return 3 * exp(-5.45 / t) if t > 0 else 0

    assert round(ratio(2.79), 3) == 0.425 and round(ratio(2.6), 3) == 0.369 and round(ratio(3.0), 3) == 0.488
    f = pl.Frame(c, (0, 6), (0, 1.3), box=(1.4, 1.35, 10.6, 5.7))
    f.axes("", "", xticks=range(7), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), over=0.2)
    f.curve(ratio, 0, 6, color=FACTOR, width=1.6)
    c.path([f(0, ratio(2.79)), f(2.79, ratio(2.79)), f(2.79, 0)], color=MEASURED, width=1.0, dash="dashed")
    c.circle(f(2.79, ratio(2.79)), 0.08, color=MEASURED, width=0.5, fill=MEASURED, layer=MARK)
    words(c, *(f(1.05, ratio(2.79)) + (0, 0.27)), "0.425", color=MEASURED)
    words(c, *(f(2.79, 0.16) + (0.15, 0)), "2.79 K", pos="right", color=MEASURED)
    words(c, 6.0, 0.4, "$T$ / K")
    words(c, 0.4, 6.35, "molecules on the next level for one on the lowest", pos="right")

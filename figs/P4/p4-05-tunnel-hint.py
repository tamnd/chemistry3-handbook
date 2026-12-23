"""P4, Chapter 5, fig:war-tunnel. An invented constant with a second, flat way: 20 kJ/mol over the barrier, and a part that does not grow."""

from _p4_05 import COLD, GREY, LINE, READY, WARM, WIDE, R, frame, math, page, text

from chb.figlib import figure

H, E = 2.7, 20
over = lambda x: -E * 1e3 / R * (x / 1e3 - 1 / 300)         # noqa: E731, ln k over the barrier; x = 1000/T
total = lambda x: math.log(math.exp(over(x)) + math.exp(-9))        # noqa: E731
assert total(10) - over(10) > 6 and abs(total(3) - over(3)) < 0.01


@figure("p4-05-tunnel-hint", size=(WIDE, H), kind="graph",
        alt="The logarithm of an invented constant against 1/T from 2 to 14 per 1000 kelvin. In the warm, left, it follows a steep dashed straight line. In the cold it leaves this line and runs "
            "flat.")
def tunnel(c):
    page(c, WIDE, H)
    f = frame(c, (2, 14), (-16, 4), (0.9, 0.95, 8.8, 5.8))
    f.axes("1000/T", r"\ln k", r"\mathrm{K}^{-1}", "", xticks=(2, 4, 6, 8, 10, 12, 14), yticks=(), over=0.25)
    c.segment(f(2, over(2)), f(9.9, over(9.9)), color=GREY, width=1.0, dash="dashed")
    f.curve(total, 2, 13.8, color=LINE, width=1.9)
    text(c, *f(8.6, over(8.6)), "over the barrier only", GREY, "left", gap=10, size="footnotesize")
    text(c, *f(11.2, -9), "through the barrier", READY, "above", gap=6)
    text(c, 1.1, 1.25, "warm", WARM, "right", gap=0, size="footnotesize")
    text(c, 8.7, 1.25, "cold", COLD, "left", gap=0, size="footnotesize")

"""P6, Chapter 1, fig:thr-flashes-ratio. The variance of the counts of 1910 divided by their mean, for each part and for all."""

from _p6_01 import FACTOR, FULL, GREY, MEASURED, measured, page, pl, sqrt, words

from chb.figlib import figure


@figure("p6-01-flashes-ratio", size=(FULL, 2.6), kind="graph",
        alt="Five points with bars. The ratios are 0.945, 0.965, 0.979 and 0.915 for the four parts, and 0.954 for "
            "all 2608 intervals, with a shorter bar. The bars of parts 2 and 3 cross the line at 1, and the other "
            "bars end just below it.")
def f(c):
    page(c, FULL, 2.6)
    rowsum = ((792, 3179, 3.794), (596, 2334, 3.778), (632, 2373, 3.676), (588, 2211, 3.441), (2608, 10097, 3.695))
    f = pl.Frame(c, (0.4, 5.6), (0.80, 1.10), box=(1.6, 1.35, 12.6, 5.6))
    f.axes("", "", xticks=(), yticks=(0.8, 0.9, 1.0, 1.1), yticklabels=["0.8", "0.9", "1.0", "1.1"], over=0.2)
    words(c, 1.6, 6.05, "variance / mean", pos="right")
    c.segment(f(0.4, 1), f(5.6, 1), color=FACTOR, width=1.3, dash="dashed")
    words(c, *(f(0.5, 1.0) + (0, 0.05)), "pure chance", pos="above right", color=FACTOR)
    out = []
    for i, (n, flashes, var) in enumerate(rowsum):
        ratio, bar = var / (flashes / n), sqrt(2 / n)
        out.append(round(ratio, 3))
        lo, hi = f(i + 1, ratio - bar), f(i + 1, ratio + bar)
        c.segment(lo, hi, color=MEASURED, width=1.1)
        for q in (lo, hi):
            c.segment(q - (0.1, 0), q + (0.1, 0), color=MEASURED, width=1.1)
        measured(c, [f(i + 1, ratio)], r=0.09)
        words(c, *(f(i + 1, ratio) + (0.12, 0)), f"{ratio:.3f}", pos="right")
        words(c, f(i + 1, 0.8)[0], 1.0, f"part {i + 1}" if i < 4 else "all")
        words(c, f(i + 1, 0.8)[0], 0.5, f"{n}" , color=GREY)
    words(c, 1.5, 0.5, "intervals", pos="left", color=GREY)
    assert out[:3] == [0.945, 0.965, 0.979] and out[3:] == [0.915, 0.954], out

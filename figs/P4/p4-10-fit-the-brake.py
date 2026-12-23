"""P4, Chapter 10, fig:whl-fit. Series 1 with a brake that is too strong, the brake of the paper, and no brake."""

from _p4_10 import BACK, FORWARD, FULL, GREY, SERIES, USED, dots, frame, law, page

from chb.figlib import figure

A, B, T, X = SERIES[1]


@figure("p4-10-fit-the-brake", size=(FULL, 2.8), kind="graph",
        alt="The part x that has reacted against the time from 0 to 150 minutes. Eight measured points of series 1 lie on the full line of the "
            "law with the number 10. The dashed line without a brake runs above them, to 0.289. The dotted line with the number 2 runs "
            "below them, to about 0.22.")
def fit(c):
    page(c, FULL, 2.8)
    f = frame(c, (0, 150), (0, 0.3), (1.0, 0.95, 10.3, 6.25))
    f.axes("t", "x", "min", "", xticks=range(0, 151, 30), yticks=(0, 0.1, 0.2, 0.3), over=0.25)
    for ten, colour, dash, words, dy in ((None, BACK, "dashed", "no brake", 0.1), (10, FORWARD, "solid", "the paper, 10", 0),
                                         (2, GREY, "densely dotted", "too strong, 2", 0)):
        ts, xs = law(A, B, ten=ten)
        f.curve((ts, xs), color=colour, dash=dash)
        c.text(f(150, xs[-1]), words, pos="right", gap=4, color=colour, tick=True)
    dots(c, f, T, X, USED, r=2.1)

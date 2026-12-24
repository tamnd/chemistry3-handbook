"""P6, Chapter 2, fig:bol-perrin-ratio. Two series of Perrin, and the factor with the constant of today."""

from _p6_02 import FACTOR, FULL, MANY, WAY, log, math, measured, page, pl, words

from chb.figlib import figure


@figure("p6-02-perrin-ratio", size=(FULL, 2.9), kind="graph",
        alt="The logarithm of the number of grains, set to zero at the lowest height, against the height from 5 to "
            "105 micrometres. The larger grains fall steeply to minus 2.1 at 95 micrometres. The smaller grains "
            "fall slowly to minus 0.69 at 105 micrometres. A dashed line of the factor lies a little above each "
            "series.")
def f(c):
    page(c, FULL, 2.9)
    big = ((5, 100), (35, 47), (65, 22.6), (95, 12))
    small = ((5, 200), (30, 170), (55, 146), (80, 116), (105, 100))
    f = pl.Frame(c, (0, 110), (-2.4, 0.15), box=(1.4, 1.35, 9.9, 6.1))
    f.axes("", "", xticks=(5, 35, 65, 95), yticks=(-2, -1.5, -1, -0.5, 0), over=0.2)
    for data, r, slope, s, color in ((big, 0.212e-6, 0.0236, "larger grains", WAY), (small, 0.14e-6, 0.00693, "smaller grains", MANY)):
        (y0, n0), (y1, n1) = data[0], data[-1]
        fall = log(n0 / n1) / (y1 - y0)
        today = 4 / 3 * math.pi * r**3 * 206.7 * 9.81 / (1.380649e-23 * 293.15) * 1e-6
        assert abs(fall / slope - 1) < 0.003 and abs(today - {0.212e-6: 0.0200, 0.14e-6: 0.00576}[r]) < 0.00006, (fall, today)
        c.segment(f(y0, 0), f(y1, -fall * (y1 - y0)), color=color, width=1.3)
        c.segment(f(y0, 0), f(y1, -today * (y1 - y0)), color=FACTOR, width=1.2, dash="dashed")
        measured(c, [f(y, log(n / n0)) for y, n in data])
        words(c, 10.2, f(0, -fall * (y1 - y0))[1], s, pos="right", color=color)
    words(c, 5.6, 0.45, "height / µm")
    words(c, 0.4, 6.75, "logarithm of (grains / grains at 5 µm)", pos="right")
    c.segment((10.2, 3.0), (10.8, 3.0), color=FACTOR, width=1.2, dash="dashed")
    words(c, 10.95, 3.0, "factor, 20 °C", pos="right", color=FACTOR)

"""F1, Chapter 5, fig:are-prob-overlap. Two bells that overlap, cut at the valley."""

from _f1_05 import AREA, CURVE, GAP, THIRD, peak, peak_area

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

A, B = (80, 3, 20), (30, 4, 31)                        # height in mV, sigma in s, place in s


def both(t):
    return peak(t, *A) + peak(t, *B)


@figure("f1-05-prob-overlap", size=(FULL, 3.2), kind="graph",
        alt="A signal in millivolts against the time from 5 to 45 seconds. A high peak of 80 millivolts at 20 seconds runs into a low "
            "one of 30 millivolts at 31 seconds. The valley between them is at 27 seconds, 23 millivolts high, and a dashed line cuts "
            "there. The free side of the high peak is at half height at 16.5 seconds, that of the low one at 35.7 seconds.")
def prob_overlap(c):
    ts = [5 + 0.01 * i for i in range(5001)]
    cut = min((t for t in ts if 20 < t < 31), key=both)
    left, right = sum(both(t) for t in ts if t < cut) * 0.01, sum(both(t) for t in ts if t >= cut) * 0.01
    assert round(left) == 639 and round(right) == 263 and round(cut, 1) == 26.8 and round(both(cut)) == 23
    assert round(peak_area(80, 3)) == 602 and round(peak_area(30, 4)) == 301
    f = ph.Frame(c, (5, 45), (0, 90), box=(0, 0, 14.8, 7.0))
    for a, b, hue in ((5, cut, AREA), (cut, 45, THIRD)):
        xs = [a + (b - a) * i / 100 for i in range(101)]
        c.polygon([f(a, 0), *(f(t, both(t)) for t in xs), f(b, 0)], fill=tint(hue, 0.75), color="none", width=0)
    f.axes("", "", "", "", xticks=(5, 10, 15, 20, 25, 30, 35, 40, 45), yticks=(0, 15, 30, 40, 60, 80), over=0.3)
    c.curve([f(t, both(t)) for t in ts[:4001:20]], color=CURVE, width=1.8)
    c.segment(f(cut, 0), f(cut, 52), color=GAP, width=1.2, dash="dashed")
    c.text(f(cut, 57), "cut", pos="center", color=GAP)
    c.text(f(20, 12), "639", pos="center", color=AREA)
    c.text(f(31.5, 9), "263", pos="center", color=THIRD)
    c.text((0.1, 7.7), "signal (mV)", pos="right", gap=0)
    c.text((14.8, -1.25), "time (s)", pos="left", gap=0)

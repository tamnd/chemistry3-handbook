"""B1, Chapter 6, fig:hbn-read-load. Two invented carriers with one seat, half pressures 1 and 6 kPa."""

from _b1 import page
from _b1_06 import curve, frame, load, words
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

H = 2.5
A, B = 1.0, 6.0
assert [round(load(p, A, 1), 2) for p in (12, 9, 3)] == [0.92, 0.90, 0.75] and [round(load(p, B, 1), 2) for p in (12, 9, 3)] == [0.67, 0.60, 0.33]


@figure("b1-06-check-read-load", size=(FULL, H), kind="graph",
        alt="A graph with a fine grid: the share of taken seats against the pressure of oxygen from 0 to 14 kilopascals. Curve A crosses one half at 1 kilopascal and is flat after that. Curve B crosses one half at 6 kilopascals and rises slowly. Both are bent from the start.")
def f(c):
    page(c, FULL, H)
    f = frame(c, 1.3, 1.0, 10.8, 4.6, xticks=range(15))
    for k in range(1, 10):
        c.segment(f(0, k / 10), f(14, k / 10), color="light", width=0.5, layer=BACK)
    curve(c, f, A, 1, "#0F6868")
    curve(c, f, B, 1, "#B45309")
    words(c, f(14, load(14, A, 1)), "A", "right", "#0F6868", gap=4)
    words(c, f(14, load(14, B, 1)), "B", "right", "#B45309", gap=4)

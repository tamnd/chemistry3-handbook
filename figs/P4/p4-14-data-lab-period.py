"""P4, Chapter 14, fig:osc-lab. One minute of run 5, for the reader to count."""

from _p4_14 import FORMED, FULL, MEDIAN, PEAKS, crossings, frame, page, stretch, trace

from chb.figlib import figure

T, V = stretch(5, 600, 660)
UP = crossings(T, V, 650)
assert len(UP) == 10 and 5.8 < (UP[-1] - UP[0]) / 9 < 6.3
TOPS = [p for p in PEAKS[5] if 600 <= p <= 660]


@figure("p4-14-data-lab-period", size=(FULL, 2.5), kind="graph",
        alt="One minute of the voltage of run 5, from 600 to 660 seconds, on a grid with a line for each 5 seconds. Ten sharp peaks stand between 600 "
            "and 730 millivolts.")
def lab(c):
    page(c, FULL, 2.5)
    f = frame(c, (600, 660), (580, 740), (1.5, 1.0, 12.6, 5.3))
    f.axes("t", "U", "s", "mV", xticks=range(600, 661, 5), yticks=(580, 620, 660, 700, 740), grid=True, over=0.2)
    trace(c, f, T, V, color=FORMED, width=1.4)

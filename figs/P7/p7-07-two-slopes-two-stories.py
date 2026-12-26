"""P7, Chapter 7, fig:btv-two-slopes-two-stories. Four stories for hydrogen and the slope of each."""

from _p7 import page
from _p7_07 import grid
from _p7_numbers import TENFOLD

from chb.figlib import FULL, figure

ONE = TENFOLD[25]
assert [round(ONE / a) for a in (0.5, 1.5, 0.5, 2)] == [118, 39, 118, 30]
ROWS = [["slow step", "places on the metal", r"apparent $\alpha$", "slope"], ["first: an ion lands", "", "0.5", "118 mV"],
        ["second: an ion takes an H", "few taken", "1.5", "39 mV"], ["second: an ion takes an H", "nearly all taken", "0.5", "118 mV"],
        ["third: two H meet", "few taken", "2", "30 mV"]]


@figure("p7-07-two-slopes-two-stories", size=(FULL, 1.75), kind="drawing",
        alt="A table of four stories. First step slow: 118 millivolts for a factor of ten. Second step slow with few places taken: 39. Second step slow with "
            "nearly all places taken: 118. Third step slow with few places taken: 30.")
def stories(c):
    page(c, FULL, 1.75)
    grid(c, 0.3, 4.05, (4.9, 3.5, 2.5, 1.9), ROWS)

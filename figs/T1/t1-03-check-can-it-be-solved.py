"""T1, Chapter 3, Section 4, check question. Four drawings to judge. The program counts what is free."""

from _t1 import page, words
from _t1_03 import unit

from chb.figlib import FULL, figure

H = 3.3
# numbers of all streams, known ones
COUNT = {"A": (5, 3), "B": (5, 2), "C": (6, 5), "D": (6, 3)}
assert {k: a - b - 2 for k, (a, b) in COUNT.items()} == {"A": 0, "B": 1, "C": -1, "D": 1}
assert 60 * 0.10 + 40 * 0.30 == 0.18 * 100


@figure("t1-03-check-can-it-be-solved", size=(FULL, H), kind="drawing",
        alt="Four boxes with sugar and water. A, boil down: in 400 kg with 20 percent sugar, out a syrup with 50 percent sugar, and water at the top. B, boil down: in 250 kg, out a syrup with 60 percent sugar, and water at the top. C, mix: in 60 kg with 10 percent and 40 kg with 30 percent, out 100 kg. D, part: in 100 kg with 30 percent, out one stream with 80 percent and one stream without a number.")
def way(c):
    page(c, FULL, H)
    unit(c, 3.25, 5.9, ["boil", "down"], [["400 kg", "20 percent"]], [["?", "50 percent"]], up="water ?")
    unit(c, 10.1, 5.9, ["boil", "down"], [["250 kg", "? percent"]], [["?", "60 percent"]], up="water ?")
    unit(c, 3.25, 1.75, "mix", [["60 kg", "10 percent"], ["40 kg", "30 percent"]], [["100 kg", "? percent"]], gap=1.15)
    unit(c, 10.1, 1.75, "part", [["100 kg", "30 percent"]], [["80 percent"], ["? percent"]])
    for x, y, t in ((0.4, 7.7, "A"), (7.0, 7.7, "B"), (0.4, 3.5, "C"), (7.0, 3.5, "D")):
        words(c, x, y, t, size="large")
    words(c, 6.73, 0.2, "All percentages are the share of sugar. The rest is water.", colour="mutedtext")

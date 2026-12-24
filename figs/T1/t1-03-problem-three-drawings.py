"""T1, Chapter 3, problem. Five boxes with their known numbers. The program counts what is free."""

from _t1 import page, words
from _t1_03 import unit

from chb.figlib import FULL, figure

H = 3.6
# all numbers of the streams, known ones
COUNT = {"A": (5, 3), "B": (6, 3), "C": (5, 5), "D": (5, 2), "E": (6, 4)}
assert {k: a - b - 2 for k, (a, b) in COUNT.items()} == {"A": 0, "B": 1, "C": -2, "D": 1, "E": 0}
assert abs(500 * 0.12 - 100 * 0.6) < 1e-9 and 500 != 100 + 395


@figure("t1-03-problem-three-drawings", size=(FULL, H), kind="drawing",
        alt="Five boxes with sugar and water. A, boil down: in 1000 kg with 10 percent, out a syrup with 50 percent and water. B, mix: in 200 kg with 10 percent and a syrup with 40 percent, out a stream without numbers. C, boil down: in 500 kg with 12 percent, out 100 kg with 60 percent and 395 kg of water. D, boil down: in a juice with 15 percent, out a syrup with 45 percent and water, no mass anywhere. E, part: in 800 kg with 25 percent, out one stream with 90 percent and one with 5 percent.")
def way(c):
    page(c, FULL, H)
    down = ["boil", "down"]
    small = {"h": 1.0, "pad": 0.18}
    unit(c, 3.25, 7.45, down, [["1000 kg", "10 percent"]], [["? kg", "50 percent"]], up="water, ? kg", **small)
    unit(c, 10.1, 7.45, "mix", [["200 kg", "10 percent"], ["? kg", "40 percent"]], [["? kg", "? percent"]], gap=1.15, w=1.7, h=1.5, pad=0.18)
    unit(c, 3.25, 4.45, down, [["500 kg", "12 percent"]], [["100 kg", "60 percent"]], up="water, 395 kg", **small)
    unit(c, 10.1, 4.45, down, [["? kg", "15 percent"]], [["? kg", "45 percent"]], up="water, ? kg", **small)
    unit(c, 6.6, 1.6, "part", [["800 kg", "25 percent"]], [["? kg", "90 percent"], ["? kg", "5 percent"]], gap=1.15, h=1.5, pad=0.18)
    for x, y, t in ((0.4, 8.7, "A"), (7.2, 8.7, "B"), (0.4, 5.7, "C"), (7.2, 5.7, "D"), (3.7, 2.7, "E")):
        words(c, x, y, t, size="large")
    words(c, 6.73, 0.25, "All percentages are the share of sugar. The rest is water.", colour="mutedtext")

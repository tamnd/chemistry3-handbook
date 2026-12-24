"""T1, Chapter 8, Section 2. Which point is the mixture? The answer is in the solutions and not in the drawing."""

from _t1 import page, words
from _t1_08 import COLD, GREY, HOT, dot, plot

from chb.figlib import FULL, figure

H = 2.6
ANSWER = (100 * 80 + 300 * 20) / 400
POINTS = {"A": (25, ANSWER), "B": (50, 50), "C": (75, 65)}
assert ANSWER == 35


@figure("t1-08-check-mixture", size=(FULL, H), kind="graph",
        alt="The line between the cold stream, 300 kilograms in an hour with 20 degrees Celsius, and the hot stream, 100 kilograms in an hour with 80 degrees. Three points lie on it: A near the cold end, B in the middle, C near the hot end. The page asks which one is the mixture.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 0.75, 9.6, 5.3), (0, 100), (0, 90), (), (0, 20, 40, 60, 80), "", "Temperature, °C")
    c.segment(at(0, 20), at(100, 80), color=GREY, width=1.4)
    dot(c, at(0, 20), COLD, 0.13)
    dot(c, at(100, 80), HOT, 0.13)
    words(c, at(0, 20)[0] + 0.3, at(0, 20)[1] - 0.25, "300 kg/h with 20 °C", pos="right", colour=COLD)
    words(c, at(100, 80)[0] + 0.25, at(100, 80)[1], "100 kg/h with 80 °C", pos="right", colour=HOT)
    for k, p in POINTS.items():
        q = at(*p)
        dot(c, q, "ink", 0.11, fill="white")
        words(c, q[0] - 0.15, q[1] + 0.4, k, size="large")
    words(c, 5.6, 0.35, "from the cold end to the hot end", colour="mutedtext")

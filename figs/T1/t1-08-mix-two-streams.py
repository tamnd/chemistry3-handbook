"""T1, Chapter 8, Section 2. Each mixture of two streams of water lies on the line between the two points."""

from _t1 import page, words
from _t1_08 import COLD, GREY, HOT, dot, plot

from chb.figlib import FULL, figure

H = 2.6
X = (38 - 10) / (60 - 10)
assert f"{X:.2f}" == "0.56"


@figure("t1-08-mix-two-streams", size=(FULL, H), kind="graph",
        alt="A graph with the share of the hot stream from 0 to 100 percent across and the temperature up. A straight line leads from the cold point at 10 degrees Celsius to the hot point at 60 degrees. The point at 56 percent lies on it at 38 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.25, 11.0, 5.35), (0, 100), (0, 70), (0, 25, 50, 75, 100), (0, 10, 20, 30, 40, 50, 60), "Share of the hot stream, percent",
              "Temperature, °C")
    c.segment(at(0, 10), at(100, 60), width=1.6)
    m = at(100 * X, 38)
    c.path([at(100 * X, 0), m, at(0, 38)], color=GREY, width=0.9, dash="dashed")
    dot(c, at(0, 10), COLD, 0.13)
    dot(c, at(100, 60), HOT, 0.13)
    dot(c, m, "ink", 0.11)
    words(c, at(0, 10)[0] + 0.25, at(0, 10)[1] - 0.12, "cold water, 10 °C", pos="right", colour=COLD)
    words(c, at(100, 60)[0] + 0.1, at(100, 60)[1] + 0.35, "hot water, 60 °C", colour=HOT)
    words(c, m[0] + 0.2, m[1] - 0.2, "56 percent hot: 38 °C", pos="right")

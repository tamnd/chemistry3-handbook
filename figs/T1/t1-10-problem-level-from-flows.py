"""T1, Chapter 10, problem 2. The two flows of a tank for 40 minutes."""

from _t1_10 import FULL, IN, OUT, figure, page, plot, poly, words

H = 2.9


@figure("t1-10-problem-level-from-flows", size=(FULL, H), kind="graph",
        alt="Two flows in litres a minute against the time from 0 to 40 minutes. The inflow is flat at 10. The outflow grows evenly from 0 to 20 and crosses the inflow at 20 minutes.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 10.4, 6.1), (0, 41), (0, 21), range(0, 41, 10), range(0, 21, 5), "Time, min", "Flow, L/min", grid=True)
    poly(c, at, [(0, 10), (40, 10)], IN)
    poly(c, at, [(0, 0), (40, 20)], OUT, dash="dashed")
    words(c, 10.6, at(0, 10)[1], "in", pos="right", colour=IN)
    words(c, 10.6, at(0, 20)[1], "out", pos="right", colour=OUT)

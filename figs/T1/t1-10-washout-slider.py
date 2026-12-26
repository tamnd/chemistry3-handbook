"""T1, Chapter 10, Section 2. The still picture of the moving figure tim-washout-slider: three settings of one tank."""

from _t1_10 import FULL, GREY, IN, SALT, curve, dot, figure, math, page, plot, words

H = 3.2
CASES = ((200, 5, IN, "dashed"), (100, 5, SALT, "solid"), (100, 10, GREY, "dotted"))


@figure("t1-10-washout-slider", size=(FULL, H), kind="graph",
        alt="Three washout curves in percent of the start against the time from 0 to 100 minutes. The tank of 100 litres with 5 litres a minute has the mean time of 20 minutes. With 200 litres and the same flow the mean time is 40 minutes, and the curve is longer. With 100 litres and 10 litres a minute it is 10 minutes, and the curve is shorter. Each curve has a dot at 37 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.1, 10.6, 6.9), (0, 100), (0, 105), (0, 20, 40, 60, 80, 100), (0, 37, 100), "Time, min", "Salt, percent of the start")
    c.segment(at(0, 36.8), at(100, 36.8), color="light", width=0.8)
    for v, q, colour, dash in CASES:
        tau = v / q
        curve(c, at, lambda t, tau=tau: 100 * math.exp(-t / tau), 0, 100, colour, dash=dash)
        dot(c, at(tau, 100 * math.exp(-1)), colour)
    words(c, at(44, 0)[0], at(0, 45)[1], "200 L, 5 L/min: 40 min", pos="right", colour=IN)
    words(c, at(36, 0)[0], at(0, 72)[1], "100 L, 5 L/min: 20 min", pos="right", colour=SALT)
    c.segment((at(35, 0)[0], at(0, 72)[1]), at(8.3, 67), color="muted", width=0.6)
    words(c, at(25, 0)[0], at(0, 94)[1], "100 L, 10 L/min: 10 min", pos="right", colour=GREY)
    c.segment((at(24, 0)[0], at(0, 94)[1]), at(1.8, 86), color="muted", width=0.6)

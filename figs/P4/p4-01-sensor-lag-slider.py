"""P4, Chapter 1, fig:rat-sensor-lag-slider. The still picture of interactive/sensor-lag-slider: a sensor of 5 s, k = 0.5 per second."""

import math

from _p4_01 import FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

TAU, K = 5.0, 0.5
Q = K * TAU
reading = lambda t: (math.exp(-K * t) - Q * math.exp(-t / TAU)) / (1 - Q)     # noqa: E731
tail = lambda k: min(k, 1 / TAU)                                              # noqa: E731


@figure("p4-01-sensor-lag-slider", size=(FULL, 2.45), kind="graph",
        alt="Left, the truth falls to nothing in 8 seconds and the sensor follows slowly. Right, the constant from the tail against the "
            "true constant, both axes logarithmic: the line rises with the truth up to 0.2 per second and is flat from there. The point "
            "for 0.5 per second lies on the flat part at 0.2.")
def slider(c):
    page(c, FULL, 2.45)
    f = frame(c, (0, 30), (0, 1.05), (0.85, 0.9, 5.7, 5.4))
    f.axes("t", "S", "s", xticks=range(0, 31, 10), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], over=0.3)
    f.curve(lambda t: math.exp(-K * t), 0, 30, color=USED, width=0.8)
    f.curve(reading, 0, 30, color=HIDDEN, width=1.9)
    c.text(f(9, reading(9)), "sensor", pos="above right", gap=3, color=HIDDEN)
    c.text(f(5.2, 0.12), "truth", pos="right", gap=0, color=USED)
    lg = math.log10
    g = frame(c, (-2, 0), (-2, 0), (8.0, 0.9, 12.5, 5.4))
    names = ["0.01", "0.1", "1"]
    g.axes("k", "\\text{constant from the tail}", "1/\\text{s}", "1/\\text{s}", xticks=(-2, -1, 0), xticklabels=names, yticks=(-2, -1, 0),
           yticklabels=names, over=0.3)
    c.path([g(lg(0.2), lg(0.2)), g(0, 0)], color=USED, width=0.8, dash="dashed")
    c.path([g(-2, -2), g(lg(0.2), lg(0.2)), g(0, lg(0.2))], color=HIDDEN, width=1.6)
    c.helper(g(lg(K), -2), g(lg(K), lg(tail(K))))
    c.point(g(lg(K), lg(tail(K))), color=HIDDEN, r=3.0)
    c.label(g(lg(K), lg(tail(K))), "0.2", pos="below left", gap=5, tick=True)

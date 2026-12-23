"""P4, Chapter 14, fig:osc-model-time. The helper, its brake and the signal of the model, on a scale of powers of ten."""

import math

from _p4_14 import BRAKE, FORMED, FULL, HIDDEN, brake, frame, noyes, page, trace, ups

from chb.figlib import figure

RUN = noyes(1.0, 0.0396, 0.3, 25)
T0 = ups(RUN)[0] - 1.0
END = 13.0
RUN = [r for r in RUN if T0 <= r[0] <= T0 + END]
P = [b - a for a, b in zip(ups(noyes(1.0, 0.0396, 0.3, 25)), ups(noyes(1.0, 0.0396, 0.3, 25))[1:])]
assert f"{P[-1]:.2f}" == "5.76"


@figure("p4-14-model-against-time", size=(FULL, 2.9), kind="graph",
        alt="Three curves on a scale of powers of ten against the time. The helper sits near 0.001 and jumps up to nearly 1 every 5.76 units. The "
            "brake jumps to nearly 200 right after it and then falls along a straight line; when it falls below 1 the next jump of the helper starts. "
            "The signal goes up and down by a factor of about 80 between them.")
def model(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, END), (-3.4, 2.6), (1.7, 1.0, 11.4, 6.9))
    f.axes("\\tau", "", "", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(-3, -2, -1, 0, 1, 2),
           yticklabels=["0.001", "0.01", "0.1", "1", "10", "100"], over=0.2)
    t = [r[0] - T0 for r in RUN]
    for v, colour, w in (([math.log10(brake(r[1], r[2], 1)) for r in RUN], BRAKE, 1.3), ([math.log10(r[2]) for r in RUN], FORMED, 1.3),
                         ([math.log10(r[1]) for r in RUN], HIDDEN, 1.8)):
        trace(c, f, t, v, color=colour, width=w)
        c.text((11.55, f(0, v[-1] - (0.35 if colour == HIDDEN else 0))[1]), {BRAKE: "brake", FORMED: "signal", HIDDEN: "helper"}[colour], pos="right", gap=0, color=colour)

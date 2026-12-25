"""B1, Chapter 8, fig:mmk-fit. All 29 samples of 1913 with five computed runs from two numbers, and the misses."""

import numpy as np
from _b1 import page
from _b1_03 import graph
from _b1_08 import BRAKE, KM, MARKS, RMAX, RUN, dot, misses, plain, samples, say, share
from chb.figlib import FULL, figure


@figure("b1-08-fit-with-products", size=(FULL, 3.6), kind="graph",
        alt="Above, 29 dots of five runs, as the share of the sugar that has been split against the time, with five curves that pass close to all of them. Below, the misses of the same samples: "
            "all lie between minus 0.05 and plus 0.04, most within 0.02.")
def draw(c):
    page(c, FULL, 3.6)
    high = graph(c, 1.5, 3.55, 9.8, 4.7, (0, 220), (0, 1), range(0, 201, 50), (0, 0.25, 0.5, 0.75, 1), "", "share of the sugar that has been split", fx=lambda t: "", fy=plain)
    low = graph(c, 1.5, 1.3, 9.8, 1.75, (0, 220), (-0.06, 0.06), range(0, 201, 50), (-0.05, 0, 0.05), "time in minutes", "", fx=plain, fy=lambda v: "0" if v == 0 else f"${v:+.2f}$", zero=True)
    rows, total = misses(KM, RMAX, BRAKE)
    assert len(rows) == 29 and abs(total - 0.00938) < 1e-5
    for (s0, t, x), (_, _, m) in zip(samples(), rows):
        dot(c, high(t, x), RUN[s0], 0.095)
        dot(c, low(t, m), RUN[s0], 0.085)
    t = 220 * np.linspace(0, 1, 120) ** 1.3
    for s0, colour in RUN.items():
        curve = [share(s0, v, KM, RMAX, BRAKE) for v in t]
        c.path([high(*p) for p in zip(t, curve)], color=colour, width=1.5, dash=MARKS[s0])
        say(c, high(220, curve[-1] + {20.8: 0.03, 41.6: -0.025}.get(s0, 0)), f"{s0:g}", colour=colour)
    say(c, (12.1, 8.75), "mmol/L", "center", "mutedtext")
    say(c, low(220, 0), "misses", colour="mutedtext")

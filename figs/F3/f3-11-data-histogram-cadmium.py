"""F3, Chapter 11, fig:man-data-histogram. All results for the cadmium in the chocolate, in steps of 0.005 mg/kg."""

import math

from _f3_11 import CADMIUM, IN, KNOWN, OUT, tint

from chb.figlib import WIDE, figure

STEP = 0.005


@figure("f3-11-data-histogram-cadmium", size=(WIDE, 2.2), kind="graph",
        alt="Columns of small squares over an axis from 0 to 0.1. The tallest two have 20 and 21 squares and reach from 0.065 to 0.075. Three red-brown "
            "squares belong to D019: one at zero and two at 0.060.")
def data_histogram(c):
    def x(v):
        return 52 * v
    high = 0.098
    c.polygon([(x(0.0657), 0), (x(0.0811), 0), (x(0.0811), 23 * high), (x(0.0657), 23 * high)], fill=tint(KNOWN, 0.84), color=tint(KNOWN, 0.84),
              width=0.2)
    c.segment((x(0.0734), 0), (x(0.0734), 23 * high), color=KNOWN, width=0.8)
    c.text((x(0.0734), 23 * high), "certified", pos="above", color=KNOWN)
    count = {}
    for name in ["D019", *[k for k in CADMIUM if k != "D019"]]:
        for v in CADMIUM[name]:
            k = math.floor(v / STEP + 1e-9)
            n = count.get(k, 0)
            count[k] = n + 1
            color = OUT if name == "D019" else IN
            c.polygon([(x(k * STEP) + 0.02, n * high), (x((k + 1) * STEP) - 0.02, n * high), (x((k + 1) * STEP) - 0.02, (n + 0.85) * high),
                       (x(k * STEP) + 0.02, (n + 0.85) * high)], fill=color if name == "D019" else tint(IN, 0.35), color=color, width=0.2)
    assert sum(count.values()) == 62 and (count[13], count[14], count[0]) == (20, 21, 1)
    c.segment((0, 0), (x(0.1), 0), width=0.6)
    for t in (0, 0.02, 0.04, 0.06, 0.08, 0.1):
        c.tick((x(t), 0))
        c.label((x(t), 0), f"{t:.2f}", pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(0.05), -0.44), "cadmium, mg in 1 kg", pos="center")
    c.text((x(0.0025), 0.14), "D019", pos="above", size="footnotesize", color=OUT)

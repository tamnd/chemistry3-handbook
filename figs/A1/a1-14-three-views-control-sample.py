"""A1, Chapter 14, fig:qua-three-views. The control sample as a rack of small bottles, as equal portions of one mixture, and as points of a chart."""

import numpy as np
from _a1_14 import ANALYTE, Chart, page, tint, vial, words

from chb.figlib import FULL, figure, style

COLOURS = "schematic"
VALUES = (0.6, -0.9, 0.2, 1.3, -0.4, -1.5, 0.8, 0.1, -0.7)


@figure("a1-14-three-views-control-sample", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three views. What you see: a rack with twenty equal small bottles. What the particles do: three bottles in large, each with four blue particles of the analyte among the same number of grey ones. "
            "What the notebook says: nine points around a middle line between two limits.")
def views(c):
    page(c, FULL, 2.55)
    y0, y1 = 0.72, 5.75
    for a, b, head, foot in ((0.1, 4.3, "What you see", "one bottle each morning"), (4.5, 8.7, "What is in them", "the same in each"), (8.9, 13.36, "What the notebook says", "one point for each bottle")):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], color="light", width=style.AXIS, closed=True, layer=0)
        words(c, ((a + b) / 2, 6.1), head)
        words(c, ((a + b) / 2, 0.35), foot, colour="mutedtext")
    for j in range(4):
        y = 1.05 + 1.17 * j
        c.polygon([(0.3, y - 0.12), (4.1, y - 0.12), (4.1, y), (0.3, y)], fill="#D8C3A5", color="#8B6B43", width=0.6)
        for i in range(5):
            if (i, j) != (4, 3):
                vial(c, 0.72 + 0.74 * i, y, h=0.95)
    rng = np.random.default_rng(5)
    for k in range(3):
        x, w = 5.2 + 1.4 * k, 1.16
        c.rounded_rect(x - w / 2, 1.2, x + w / 2, 4.9, 0.12, fill="#FFF7EA", color="#7C97A6", width=1.1)
        c.polygon([(x - 0.3, 4.9), (x + 0.3, 4.9), (x + 0.3, 5.3), (x - 0.3, 5.3)], fill="#4B5563", color="#374151", width=0.6)
        places = [(x - 0.38 + 0.38 * i, 1.5 + 0.44 * j) for i in range(3) for j in range(8)]
        blue = {int(v) for v in rng.choice(24, 4, replace=False)}
        for m, (a, b) in enumerate(places):
            p = (a + rng.uniform(-0.05, 0.05), b + rng.uniform(-0.07, 0.07))
            on = m in blue
            c.circle(p, 0.14 if on else 0.12, n=24, fill=tint(ANALYTE, 0.25) if on else "#D6D9DE", color=ANALYTE if on else "#6B7280", width=0.9 if on else 0.5)
    chart = Chart(c, (9.05, 1.5, 13.2, 5.1), 9)
    chart.points(VALUES)

"""A1, Chapter 13, fig:ubg-standardisations. Three concentrations of the thiosulfate, computed from the readings of the data lab."""

import numpy as np
from _a1_13 import IODINE, STRUT, W, dot, graph, page, tint
from chb.figlib import FULL, figure

H = 2.1
RUNS = ((0.2552, 26.01), (0.2537, 25.88), (0.2561, 26.08))
CONC = [6 * m * 0.999954 / 294.185 / v * 1000 for m, v in RUNS]
MEAN, S = float(np.mean(CONC)), float(np.std(CONC, ddof=1))
assert [f"{x:.5f}" for x in (*CONC, MEAN)] == ["0.20010", "0.19992", "0.20027", "0.20010"] and f"{S / MEAN * 100:.2f}" == "0.09"


@figure("a1-13-three-standardisations", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three points on an axis from 0.1996 to 0.2006 mol/L: 0.20010, 0.19992 and 0.20027. A line stands at the mean of 0.20010, with a grey band of one standard deviation to each side.")
def runs(c):
    page(c, FULL, H)
    f = graph(c, (0.1996, 0.2006), (0, 4), (1.7, 1.2, W - 0.4, 4.6), "concentration of the thiosulfate, in mol/L", "", [0.1996, 0.1998, 0.2000, 0.2002, 0.2004, 0.2006], [1, 2, 3],
              ["0.1996", "0.1998", "0.2000", "0.2002", "0.2004", "0.2006"], [r"\text{run 3}", r"\text{run 2}", r"\text{run 1}"], grid=False)
    c.polygon([f(MEAN - S, 0), f(MEAN + S, 0), f(MEAN + S, 4), f(MEAN - S, 4)], fill=tint("#6B7280", 0.8), color=None, layer=0)
    c.segment(f(MEAN, 0), f(MEAN, 4), color="ink", width=1.6)
    c.text(f(MEAN, 4), STRUT + "mean 0.20010", pos="above")
    for k, x in enumerate(CONC):
        dot(c, f(x, 3 - k), IODINE, 0.13)
        c.text(f(x, 3 - k), STRUT + f"{x:.5f}", pos="right", gap=7)

"""A1, Chapter 10, fig:bee-valley. The relative error of a concentration against the absorbance, for two sizes of a constant error of the light."""

import numpy as np
from _a1_10 import ANALYTE, PRODUCT, STRUT, W, page, price, tint, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A = np.linspace(0.02, 2.2, 800)
assert abs(A[np.argmin(price(A))] - 0.434) < 0.003 and f"{price(0.4343):.2f}" == "1.36" and f"{price(0.4343, 0.0028):.2f}" == "0.76"
assert price(np.array([0.1, 1.0])).max() < 2.8


@figure("a1-10-best-darkness", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Two curves with the shape of a valley: the error of the concentration in percent against the absorbance from 0 to 2.2. For half a percent of light the floor is 1.36 percent "
            "at 0.434. For 0.28 percent of light it is 0.76 percent at the same place. The range from 0.1 to 1 is shaded.")
def valley(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 2.2), (0, 10), box=(1.0, 1.3, W - 0.3, 7.2))
    a, b = f(0.1, 0)[0], f(1.0, 0)[0]
    c.polygon([(a, 1.3), (b, 1.3), (b, 7.2), (a, 7.2)], fill=tint(PRODUCT, 0.88), color=None, layer=0)
    f.axes("", "", "", "", xticks=(0, 0.5, 1.0, 1.5, 2.0), xticklabels=("0", "0.5", "1", "1.5", "2"), yticks=(0, 2, 4, 6, 8, 10), yticklabels=("0", "2", "4", "6", "8", "10"), grid=True)
    for dt, colour, dash in ((0.005, ANALYTE, "solid"), (0.0028, PRODUCT, "dashed")):
        y = price(A, dt)
        f.curve((A[y <= 10], y[y <= 10]), color=colour, width=2.2, dash=dash)
        c.circle(f(0.434, price(0.434, dt)), 0.1, fill=colour, color=None)
    c.text((f(0.434, 0)[0], f(0, 2.25)[1]), STRUT + r"1.36\,\% at 0.434", color=ANALYTE)
    c.text(f(1.5, 6.2), STRUT + r"light wrong by 0.5\,\%", pos="left", color=ANALYTE)
    c.text(f(1.72, 2.1), STRUT + r"by 0.28\,\%", pos="right", color=PRODUCT)
    c.text(((a + b) / 2, 6.85), STRUT + "from 0.1 to 1", color="#0F766E")
    c.text((W - 0.3, 0.35), STRUT + "absorbance", pos="left", color="mutedtext")
    yaxis(c, "error of the concentration, percent", 7.6)

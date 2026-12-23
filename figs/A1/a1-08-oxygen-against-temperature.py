"""A1, Chapter 8, fig:rdx-temperature. The oxygen of saturated fresh water from 0 to 35 °C at 760 mmHg, from the table of the US
Geological Survey (data/A1/oxygen-in-water)."""

import numpy as np
from _a1_08 import ANALYTE, STRUT, graph, oxygen, page, smooth

from chb.figlib import FULL, figure

H = 2.5
DATA = [(t, most) for t, _, most in oxygen() if t <= 35]
SEEN = {t: y for t, y in DATA if t in (0, 20, 30)}
assert SEEN == {0: 14.62, 20: 9.09, 30: 7.56}


@figure("a1-08-oxygen-against-temperature", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve that falls and gets flatter. Fresh water in contact with air holds 14.62 milligrams of oxygen in a litre at 0 degrees Celsius, 9.09 at "
            "20 degrees and 7.56 at 30 degrees.")
def most(c):
    page(c, FULL, H)
    f = graph(c, (0, 36.5), (0, 16), (1.2, 1.15, 12.9, 5.45), "temperature, °C", "oxygen, mg/L", range(0, 36, 5), range(0, 17, 4))
    xs = np.linspace(0, 35, 141)
    ys = smooth(DATA, xs)
    c.polygon([f(0, 0), *f.pts(xs, ys), f(35, 0)], fill="#E3EDFB", color=None, layer=0)
    f.curve((xs, ys), color=ANALYTE, width=2.0)
    for t, y in DATA:
        c.circle(f(t, y), 0.09, n=24, fill=ANALYTE, color="white", width=0.6)
        if t in SEEN:
            c.text(f(t, y), STRUT + f"{y:.2f}", pos="above right", gap=5)
    c.text(f(17.5, 3.2), STRUT + "what the water can hold", color="mutedtext")

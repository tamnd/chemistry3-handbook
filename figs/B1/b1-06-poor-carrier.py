"""B1, Chapter 6, fig:hbn-poor-carrier. Three carriers with one seat between 13.3 and 2.7 kPa."""

import math

from _b1 import page
from _b1_06 import LUNG, WORK, curve, dot, frame, load, words
from chb.figlib import FILL, FULL, figure

H = 2.35
BEST = math.sqrt(LUNG * WORK)
KINDS = ((0.31, "firm", "#0F6868"), (BEST, "best", "#86198F"), (30.0, "loose", "#B45309"))
assert round(BEST, 1) == 6.0
assert [round(load(LUNG, h, 1) - load(WORK, h, 1), 2) for h, _, _ in KINDS] == [0.08, 0.38, 0.22]


@figure("b1-06-poor-carrier", size=(FULL, H), kind="graph",
        alt="Three small graphs of the share of taken seats against pressure, each with dots at 2.7 and 13.3 kilopascals. Firm, half pressure 0.31: from 0.98 to 0.90, delivered 0.08. Best, half pressure 6.0: from 0.69 to 0.31, delivered 0.38. Loose, half pressure 30: from 0.31 to 0.08, delivered 0.22.")
def f(c):
    page(c, FULL, H)
    for k, (half, name, colour) in enumerate(KINDS):
        f = frame(c, 0.85 + 4.4 * k, 1.0, 3.0, 3.6, xticks=(0, 5, 10), words=False)
        c.label(f(0, 1.08), "Y", pos="right", gap=4)
        words(c, (f(7, 0)[0], 0.3), "pressure in kPa", "center", "ink")
        a, b = load(WORK, half, 1), load(LUNG, half, 1)
        c.polygon([f(0, a), f(14, a), f(14, b), f(0, b)], fill="#F1E7D8", color=None, layer=FILL)
        curve(c, f, half, 1, colour)
        dot(c, f(WORK, a), colour)
        dot(c, f(LUNG, b), colour)
        words(c, (f(7, 0)[0], 5.35), f"{name}, half at {half:.2g} kPa" if half > 1 else f"{name}, half at {half} kPa", "center", colour)
        y = {"firm": 0.5, "best": 0.14, "loose": 0.62}[name]
        words(c, f(7.3, y), f"gives {100 * (b - a):.0f} of 100", "center", "ink")

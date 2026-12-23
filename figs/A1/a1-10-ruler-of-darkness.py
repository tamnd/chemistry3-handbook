"""A1, Chapter 10, fig:bee-ruler. The absorbance above and the light that comes through below, on one ruler."""

import math

from _a1_10 import ANALYTE, EDGE, STRUT, W, page, srgb

from chb.figlib import FULL, figure

COLOURS = "real"
X0, UNIT, LOW, HIGH = 0.75, 3.95, 1.55, 2.35
BELOW = ((0, "100%"), (math.log10(2), "50%"), (2 * math.log10(2), "25%"), (1, "10%"), (2, "1%"), (3, "0.1%"))
for a, words in BELOW:
    assert abs(100 * 10 ** -a - float(words[:-1])) < 1e-9


@figure("a1-10-ruler-of-darkness", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="A ruler that gets darker from left to right. Above it the absorbance goes in equal steps from 0 to 3. Below it stand 100, 50, 25, 10, 1 and 0.1 percent of "
            "light. Arches of 0.301 are marked half, arches of 1 are marked a tenth.")
def ruler(c):
    page(c, FULL, 2.0)
    x = lambda a: X0 + UNIT * a
    for k in range(150):
        a = 3 * k / 150
        c.polygon([(x(a), LOW), (x(a + 0.0205), LOW), (x(a + 0.0205), HIGH), (x(a), HIGH)], fill=srgb([10 ** -a] * 3), color=None)
    c.polygon([(x(0), LOW), (x(3), LOW), (x(3), HIGH), (x(0), HIGH)], color=EDGE, width=0.9)
    for k in range(7):
        c.segment((x(k / 2), HIGH), (x(k / 2), HIGH + (0.2 if k % 2 == 0 else 0.13)), color=ANALYTE, width=1.1)
        c.text((x(k / 2), HIGH + 0.45), STRUT + ("0", "0.5", "1", "1.5", "2", "2.5", "3")[k], color=ANALYTE)
    for a, words in BELOW:
        c.segment((x(a), LOW - 0.18), (x(a), LOW), color="ink", width=1.0)
        c.text((x(a), LOW - 0.45), STRUT + words.replace("%", r"\,\%"))
    step = math.log10(2)
    for a, b, high, words in ((0, step, 0.33, "half"), (step, 2 * step, 0.33, "half"), (1, 2, 0.5, "a tenth"), (2, 3, 0.5, "a tenth")):
        way = [(x(a + (b - a) * t / 24), HIGH + 0.75 + 4 * high * (t / 24) * (1 - t / 24)) for t in range(25)]
        c.path(way, color="muted", width=1.0, arrow="->")
        c.text((x((a + b) / 2), HIGH + 0.75 + high + 0.27), STRUT + words, color="mutedtext")
    c.text((x(3) + 0.1, HIGH + 1.95), STRUT + "absorbance", pos="left", color=ANALYTE)
    c.text((x(0) - 0.6, 0.35), STRUT + "light that comes through", pos="right", color="mutedtext")

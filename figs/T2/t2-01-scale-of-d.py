"""T2, Chapter 1, fig:stw-scale-of-d. The diffusion coefficients of the chapter on one line in powers of ten, from metal to gas."""

from _t2 import MOLECULES, STILL, WATER, words
from _t2_01 import BACK, MARK, math, page, rect, ten

from chb.figlib import FULL, figure

AIR = (("water vapour in air", 2.5e-5), ("carbon dioxide in air", 1.6e-5))
WET = (("water in water", 2.3e-9), ("oxygen in water", 2.1e-9), ("sugar in water", 5.2e-10))
DRY = (("gold in lead, 200 °C", 1.0e-11), ("hydrogen in iron, 10 °C", 1.7e-13))


@figure("t2-01-scale-of-d", size=(FULL, 2.9), kind="graph",
        alt="A line from 10 to the minus 34 to 10 to the minus 4 square metres per second. Aluminium in copper stands far on the "
            "left. Hydrogen in iron, gold in lead, sugar, oxygen and water in water, and two gases in air stand on the right quarter.")
def views(c):
    page(c, FULL, 2.9)
    at = lambda d: 12.7 + (math.log10(d) + 4) * 0.385                  # noqa: E731
    y = 1.9
    for a, b, ink in ((1e-34, 1e-10, STILL), (1e-10, 1e-8, WATER), (1e-6, 1e-4, MOLECULES)):
        rect(c, at(a), y, at(b), y + 0.4, colour=ink, fill=ink, k=0.7, width=0.8, layer=BACK)
    c.arrow((0.7, y), (13.2, y), color="ink", width=1.0)
    for p in range(-34, -3, 5):
        c.segment((at(10.0**p), y), (at(10.0**p), y - 0.12), color="ink", width=0.8)
        words(c, at(10.0**p), y - 0.42, ten(p))
    words(c, 12.9, 0.85, "diffusion coefficient in square metres per second", pos="left")
    low = {"water vapour in air": 6.6, "carbon dioxide in air": 6.0, "water in water": 5.4, "oxygen in water": 4.8, "sugar in water": 4.2,
            "gold in lead, 200 °C": 3.6, "hydrogen in iron, 10 °C": 3.0}
    for row, ink in ((AIR, MOLECULES), (WET, WATER), (DRY, STILL)):
        for name, d in row:
            x, h = at(d), low[name]
            c.segment((x, y + 0.2), (x, h), color=ink, width=0.6)
            c.segment((x, h), (8.2, h), color=ink, width=0.6)
            c.circle((x, y + 0.2), 0.085, fill=ink, color=ink, width=0.4, layer=MARK)
            words(c, 8.1, h, name, pos="left", colour=ink)
    x = at(1.3e-34)
    c.segment((x, y + 0.2), (x, 3.0), color=STILL, width=0.6)
    c.circle((x, y + 0.2), 0.085, fill="#FFFFFF", color=STILL, width=1.2, layer=MARK)
    words(c, x - 0.15, 3.35, ["aluminium in copper,", "20 °C, carried down"], pos="right", colour=STILL)

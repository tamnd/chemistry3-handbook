"""P3, Chapter 1, fig:zer-ladder. Points of the scale of 1990 (bipm2018) on an axis where each rung doubles the temperature, and the instruments between them."""

import math

from _p3 import STRUT, page
from _p3_01 import GREY

from chb.figlib import FULL, figure, tint

W, H = FULL, 3.5
LEFT = (("helium boils", 4.22), ("neon, triple point", 24.5561), ("argon, triple point", 83.8058), ("water, triple point", 273.16), ("silver freezes", 1234.93))
RIGHT = (("hydrogen, triple point", 13.8033), ("nitrogen boils", 77.36), ("mercury, triple point", 234.3156), ("tin freezes", 505.078), ("copper freezes", 1357.77))
TOOLS = (("vapour of helium", 0.65, 5.0, "#1D4ED8", 11.05), ("gas thermometer", 3.0, 24.5561, "#0F6868", 11.45), ("platinum wire", 13.8033, 1234.93, "#B45309", 11.05), ("light", 1234.93, 2600, "#BE123C", 11.45))


@figure("p3-01-ladder-of-temperatures", size=(W, H), kind="drawing",
        alt="A ladder whose rungs stand for 2, 4, 8 and so on up to 2048 kelvin. Beside it stand baths: helium boils at 4.22, hydrogen 13.8033, neon 24.5561, nitrogen boils at 77.36, argon 83.8058, "
            "mercury 234.3156, water 273.16, tin freezes at 505.078, silver at 1234.93, copper at 1357.77. Coloured bars on the right give the instruments: vapour of helium up to 5 kelvin, a gas "
            "thermometer from 3 to 24.6, a platinum wire from 13.8 to 1234.93, and light above.")
def ladder(c):
    page(c, W, H)
    lo, hi = 0.45, 8.35

    def up(k):
        return lo + (hi - lo) * (math.log2(k) - 1) / 10.45

    x0, x1 = 5.1, 6.0
    for x in (x0, x1):
        c.segment((x, lo - 0.25), (x, hi), color=GREY, width=2.2)
    for n in range(1, 12):
        y = up(2 ** n)
        c.segment((x0, y), (x1, y), color=GREY, width=1.0)
        c.label(((x0 + x1) / 2, y + 0.04), f"{2 ** n}", pos="above", size="footnotesize", gap=1, tick=True)
    for rows, x, s in ((LEFT, x0, -1), (RIGHT, x1, 1)):
        for name, k in rows:
            y = up(k)
            c.segment((x, y), (x + 0.28 * s, y), color="ink", width=1.6)
            value = f"{k:,.2f}".replace(",", "") if k not in (24.5561, 83.8058, 13.8033, 234.3156, 505.078) else f"{k:.2f}"
            c.text((x + 0.38 * s, y), STRUT + name + ", " + value + " K", pos="right" if s > 0 else "left", gap=0)
    for name, a, b, colour, x in TOOLS:
        ya, yb = max(lo - 0.25, up(a) if a > 1.6 else lo - 0.25), min(up(b), hi + 0.2)
        c.polygon([(x, ya), (x + 0.28, ya), (x + 0.28, yb), (x, yb)], fill=tint(colour, 0.5), color=colour, width=0.8)
        y = {"platinum wire": up(120), "light": up(1900), "gas thermometer": up(8.5), "vapour of helium": up(2.05)}[name]
        words = {"platinum wire": ("platinum", "wire"), "light": ("light",), "gas thermometer": ("gas",), "vapour of helium": ("vapour", "of helium")}[name]
        for i, t in enumerate(words):
            c.text((11.85, y + 0.42 * ((len(words) - 1) / 2 - i)), STRUT + t, pos="right", gap=0, color=colour)
    c.text((0.1, hi + 0.2), STRUT + "each rung is twice as hot", pos="right", gap=0, color="mutedtext")

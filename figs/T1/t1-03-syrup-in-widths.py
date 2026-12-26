"""T1, Chapter 3, Section 3. The syrup as bands of true width. The water turns up and leaves, the sugar goes on."""

import math

from _t1 import FILL, SUGAR, WATER, page, tint, words
from _t1_numbers import JUICE, STEAM_OFF, SYRUP
from _t1_sankey import Bands

from chb.figlib import FULL, figure

H = 2.6
PER = 290.0


@figure("t1-03-syrup-in-widths", size=(FULL, H), kind="drawing",
        alt="From the left comes a thin red band of sugar, 150 kilograms, with a wide blue band of water on it, 850 kilograms. In the middle nearly all of the blue band turns upwards and leaves: 769 kilograms. To the right go the red band with the same width and a thin blue band of 81 kilograms.")
def way(c):
    page(c, FULL, H)
    b = Bands(c, PER)
    y, s, w1, w = 0.75, b.wide(JUICE["sugar"]), b.wide(SYRUP["water"]), b.wide(STEAM_OFF["water"])
    x0, x1, xa = 2.3, 11.3, 6.0
    c.path([(x0, y), (x1, y), (x1, y + s), (x0, y + s)], closed=True, color=SUGAR, width=0.7, fill=tint(SUGAR, 0.45), layer=FILL)
    c.path([(x0, y + s), (x1, y + s), (x1, y + s + w1), (x0, y + s + w1)], closed=True, color=WATER, width=0.7, fill=tint(WATER, 0.55), layer=FILL)
    r, low = 0.5, y + s + w1
    top = low + w
    arc = lambda q: [(xa + q * math.sin(a), top + r - q * math.cos(a)) for a in (math.pi / 2 * k / 30 for k in range(31))]
    c.path([(x0, low), *arc(r + w), (xa + r + w, top + r + 0.45), (xa + r, top + r + 0.45), *reversed(arc(r)), (x0, top)], closed=True, color=WATER, width=0.7,
           fill=tint(WATER, 0.55), layer=FILL)
    c.arrow((xa + r + w / 2, top + r - 0.55), (xa + r + w / 2, top + r + 0.35), width=2.0)
    words(c, xa + r + w + 0.15, top + r - 0.1, ["769 kg of water", "leave as steam"], pos="right")
    words(c, 4.0, low + w / 2, "water 850 kg")
    words(c, 1.2, y + s / 2, ["sugar", "150 kg"])
    words(c, 12.4, y + s / 2 - 0.05, ["sugar", "150 kg"])
    words(c, 12.4, y + s + w1 + 0.45, ["water", "81 kg"])
    words(c, 1.2, low + w / 2, "juice")
    words(c, 6.9, 0.38, "the sugar band keeps its width", colour="mutedtext")
    b.ruler(0.5, 4.95, 200, "200 kg")

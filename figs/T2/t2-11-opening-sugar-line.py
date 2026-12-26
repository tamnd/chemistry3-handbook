"""T2, Chapter 11, fig:scd-opening-sugar-line. From juice to a dry sack: six pictures with the mass and the share of water under each of
them, for 1000 kg of juice."""

import math

from _t2 import BACK, FILL, GREY, STILL, SUGAR, flux, page, tint, words
from _t2_01 import glass, rect
from _t2_11 import crystal, pot, steam
from chb.figlib import FULL, figure


@figure("t2-11-opening-sugar-line", size=(FULL, 2.9), kind="drawing",
        alt="Six pictures in a row from the left to the right: a jug of juice, pans in a row, one closed pan with crystals, a drum "
            "that spins, a dryer with warm air, and a sack. Under them the share of water falls from 85 percent to nearly nothing.")
def views(c):
    page(c, FULL, 2.9)
    xs = [1.15 + 2.23 * i for i in range(6)]
    JUICE, SOLID = 1000, 150
    syrup, boiled = SOLID / 0.65, SOLID / 0.90
    assert [round(v) for v in (JUICE - syrup, syrup - boiled)] == [769, 64]
    under_it = (("juice", "1000 kg", "85 \\% water"), ("syrup", "231 kg", "35 \\% water"), ("crystals in syrup", "167 kg", "10 \\% water"),
                ("wet sugar", "76 kg", "1 \\% water"), ("dry sugar", "75 kg", "0.1 \\% water"))
    y = 2.9
    # the jug
    glass(c, 0.55, y, 1.2, 1.9)
    rect(c, 0.57, y, 1.73, y + 1.6, colour=None, fill="#A3B18A", k=0.35, width=0, layer=BACK)
    # five pans, three of them drawn
    for i in range(3):
        pot(c, xs[1] - 1.0 + 0.68 * i, y + 0.2 * i, 0.6, 0.8, 0.7 - 0.12 * i, colour=STILL, k=0.75 - 0.15 * i)
        steam(c, xs[1] - 0.7 + 0.68 * i, y + 0.95 + 0.2 * i, h=0.45, n=2, gap=0.22)
    # the boiling pan
    pot(c, xs[2] - 0.75, y, 1.5, 1.6, 0.62, colour=STILL, k=0.6, lid=True)
    for p, q, t in ((-0.4, 0.35, 0.2), (0.1, 0.25, 1.1), (0.42, 0.6, 2.0), (-0.15, 0.72, 0.6), (-0.5, 0.75, 1.7)):
        crystal(c, xs[2] + p, y + q, 0.27, t)
    c.path([(xs[2] - 0.12, y + 1.6), (xs[2] - 0.12, y + 2.05), (xs[2] + 0.12, y + 2.05), (xs[2] + 0.12, y + 1.6)], color="ink", width=1.2)
    steam(c, xs[2], y + 2.15, h=0.4, n=2, gap=0.16)
    # the drum
    m = (xs[3], y + 0.85)
    c.circle(m, 0.85, color="ink", width=1.6, dash="dotted")
    c.circle(m, 0.80, color=None, fill=tint(SUGAR, 0.65), layer=BACK)
    c.circle(m, 0.52, color=SUGAR, width=0.8, fill="#FFFFFF", layer=FILL)
    c.arc(m, 0.3, 30, 300, color="ink", width=1.1, arrow="->")
    for a in (20, 110, 200, 290):
        p = math.radians(a)
        c.arrow((m[0] + 0.88 * math.cos(p), m[1] + 0.88 * math.sin(p)), (m[0] + 0.88 * math.cos(p) - 0.32 * math.sin(p), m[1] + 0.88 * math.sin(p) + 0.32 * math.cos(p)), color=STILL, width=1.1)
    # the dryer
    c.polygon([(xs[4] - 0.95, y + 0.75), (xs[4] + 0.95, y + 0.35), (xs[4] + 0.95, y + 1.25), (xs[4] - 0.95, y + 1.65)], fill=tint(GREY, 0.85), color="ink", width=1.2, layer=BACK)
    for i in range(7):
        crystal(c, xs[4] - 0.75 + 0.25 * i, y + 0.88 - 0.052 * i, 0.17, i)
    flux(c, (xs[4] + 0.85, y + 0.95), (xs[4] - 0.8, y + 1.3), "heat")
    # the sack
    x = xs[5]
    c.path([(x - 0.6, y), (x + 0.6, y), (x + 0.7, y + 0.8), (x + 0.45, y + 1.5), (x + 0.25, y + 1.7), (x + 0.4, y + 1.95), (x - 0.4, y + 1.95), (x - 0.25, y + 1.7),
            (x - 0.45, y + 1.5), (x - 0.7, y + 0.8)], closed=True, fill=tint(STILL, 0.85), color=STILL, width=1.2)
    words(c, x, y + 0.75, "sugar", colour=SUGAR)
    for i, name in enumerate(("", "five hot pans", "one more pan", "a drum", "warm air", "")):
        words(c, xs[i], 6.2, name, colour="mutedtext")
    for i in range(5):
        c.arrow((xs[i] + 0.85, 2.45), (xs[i] + 1.38, 2.45), color=GREY, width=1.0)
    for i, t in enumerate(under_it):
        words(c, xs[i] if i < 4 else (xs[4] + xs[5]) / 2, 1.3, list(t), line=0.45)

"""P7, Chapter 2, fig:sit-old-calomel. The calomel electrode, as history."""

from _p7 import STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
W = 0.85 * FULL


@figure("p7-02-old-calomel", size=(W, 2.6), kind="apparatus",
        alt="A glass tube with a smaller tube inside, cut open. In the inner tube a platinum wire ends in liquid mercury, and calomel lies "
            "below it. The outer tube holds full potassium chloride solution with crystals at the bottom and a porous plug. Beside "
            "it: 0.248 volts at 20 degrees, 0.244 volts at 25 degrees.")
def calomel(c):
    page(c, W, 2.6)
    x0, x1, y0, y1 = 0.9, 3.5, 0.6, 5.7
    m = (x0 + x1) / 2
    c.path([(x0, y0), (x1, y0), (x1, 4.9), (x0, 4.9)], closed=True, color=None, fill=tint(WATER, 0.84), layer=BACK)
    c.segment((x0, 4.9), (x1, 4.9), color=WATER, width=0.7)
    c.path([(m - 0.3, y0), (x0, y0), (x0, y1)], width=1.2)
    c.path([(m + 0.3, y0), (x1, y0), (x1, y1)], width=1.2)
    c.path([(m - 0.3, y0 - 0.12), (m + 0.3, y0 - 0.12), (m + 0.3, y0 + 0.2), (m - 0.3, y0 + 0.2)], closed=True, width=0.7,
           fill=tint("#B08D57", 0.5))
    for x, y in ((x0 + 0.25, y0 + 0.2), (x0 + 0.6, y0 + 0.18), (x1 - 0.3, y0 + 0.2), (x1 - 0.65, y0 + 0.17), (x0 + 0.42, y0 + 0.46)):
        c.path([(x - 0.13, y - 0.12), (x + 0.13, y - 0.12), (x + 0.13, y + 0.12), (x - 0.13, y + 0.12)], closed=True, width=0.5, fill="white")
    a, b = m - 0.45, m + 0.45
    c.path([(a, 2.0), (b, 2.0), (b, 2.75), (a, 2.75)], closed=True, color=None, fill="#D9D4C7")
    c.path([(a, 2.75), (b, 2.75), (b, 3.75), (a, 3.75)], closed=True, color=None, fill="#A7ADB5")
    c.segment((a, 1.78), (a, 6.1), width=1.0)
    c.segment((b, 1.78), (b, 6.1), width=1.0)
    c.path([(a, 1.78), (b, 1.78), (b, 2.0), (a, 2.0)], closed=True, width=0.5, fill=tint("#B08D57", 0.5))
    c.segment((m, 3.1), (m, 6.45), width=1.4)
    rows = (("platinum wire", (m, 5.4), 5.6), ("mercury", (b - 0.12, 3.35), 4.5), ("calomel", (b - 0.12, 2.4), 3.4),
            ("full potassium chloride", (x1 - 0.25, 1.7), 2.3), ("crystals", (x1 - 0.3, y0 + 0.2), 1.2))
    for words, p, y in rows:
        c.path([p, (4.1, y), (4.4, y)], width=0.6)
        c.circle(p, 0.05, width=0.4, fill="ink")
        c.text((4.45, y), STRUT + words, pos="right", gap=1)
    c.text((8.6, 5.6), STRUT + "20 °C: 0.248 V", pos="right", gap=0)
    c.text((8.6, 5.1), STRUT + "25 °C: 0.244 V", pos="right", gap=0)

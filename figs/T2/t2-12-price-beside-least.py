"""T2, Chapter 12, fig:mbr-price-beside-least. The least work and what real machines use for four separations, in powers of ten."""

import math

from _t2 import GREY, HEAT, MARK, WATER, page, tint, words
from _t2_01 import rect
from _t2_12 import carbon

from chb.figlib import FULL, figure


@figure("t2-12-price-beside-least", size=(FULL, 3.4), kind="graph",
        alt="Three panels with an axis in powers of ten. Fresh water: least work 1.0, machine 3 kilowatt hours for a cubic metre. "
            "Carbon dioxide for a tonne: from a chimney 44 beside 150 to 200 of work and 600 to 620 of heat, from air 126 beside "
            "218 to 694 of work and 1400 to 2780 of heat. Benzene and toluene: 1.23 beside 42 kilojoules for a mole.")
def views(c):
    page(c, FULL, 3.4)
    X0, X1 = 4.6, 12.8
    def place(v, lo, n):
        return X0 + (X1 - X0) * (math.log10(v) - lo) / n
    def row(y, name, least, runs, lo, n, unit):
        words(c, 4.3, y, name, pos="left")
        a = place(least, lo, n)
        c.circle((a, y), 0.11, fill=WATER, color=WATER, layer=MARK)
        end = max(b for _, b, _ in runs)
        c.segment((a, y), (place(end, lo, n), y), color=tint(GREY, 0.5), width=0.7, dash="dashed")
        for p, q, ink in runs:
            s, e = place(p, lo, n), place(q, lo, n)
            s, e = (s - 0.07, e + 0.07) if e - s < 0.15 else (s, e)
            if ink == HEAT:
                rect(c, s, y - 0.17, e, y + 0.17, colour=HEAT, fill=HEAT, k=0.5, layer=MARK)
            else:
                c.polygon([(s - 0.1, y), ((s + e) / 2, y + 0.19), (e + 0.1, y), ((s + e) / 2, y - 0.19)], fill="ink", color="ink", width=0.5, layer=MARK)
    def scale(y, ticks, lo, n, unit):
        c.segment((X0, y), (X1, y), color="ink", width=0.8)
        for t in ticks:
            x = place(t, lo, n)
            c.segment((x, y), (x, y - 0.1), color="ink", width=0.7)
            words(c, x, y - 0.35, str(t))
        words(c, (X0 + X1) / 2, y - 0.8, unit, colour="mutedtext")
    row(7.4, "fresh water from the sea", 1.0, [(3, 3, "ink")], -0.3, 2.3, "")
    scale(6.9, [1, 10, 100], -0.3, 2.3, "kWh for each m³")
    row(5.3, "carbon dioxide, chimney", 44, [(150, 200, "ink"), (600, 620, HEAT)], 1, 3, "")
    row(4.6, "carbon dioxide, air", 126, [(218, 694, "ink"), (1400, 2780, HEAT)], 1, 3, "")
    scale(4.1, [10, 100, 1000, 10000], 1, 3, "kWh for each tonne")
    row(2.5, "benzene and toluene", 1.23, [(42, 42, HEAT)], -0.3, 2.3, "")
    scale(2.0, [1, 10, 100], -0.3, 2.3, "kJ for each mol")
    for x, ink, name in ((0.6, WATER, "least work, computed"), (5.6, "ink", "electricity"), (9.0, HEAT, "heat")):
        if ink == WATER:
            c.circle((x, 0.45), 0.11, fill=ink, color=ink, layer=MARK)
        elif ink == HEAT:
            rect(c, x - 0.13, 0.28, x + 0.13, 0.62, colour=HEAT, fill=HEAT, k=0.5)
        else:
            c.polygon([(x - 0.17, 0.45), (x, 0.64), (x + 0.17, 0.45), (x, 0.26)], fill="ink", color="ink", width=0.5)
        words(c, x + 0.3, 0.45, name, pos="right", colour=ink)

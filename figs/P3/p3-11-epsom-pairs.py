"""P3, Chapter 11, fig:osm-epsom-pairs. The same number of ions with one charge and with two: with two many stay as pairs."""

import math

from _p3_11 import SALT_WATER, ion, page, places, rect, words

from chb.figlib import WIDE, figure


@figure("p3-11-epsom-pairs", size=(WIDE, 2.7), aspect="auto", kind="particles",
        alt="Two frames with 9 positive and 9 negative ions each. On the left, with one charge each, the ions are apart. On the right, with two charges each, 7 pairs of a positive and a negative ion touch each other, and only 4 ions are free.")
def pairs(c):
    page(c, WIDE, 2.7)
    for k, (title, sub) in enumerate((("table salt, thin", "one charge each"), ("Epsom salt", "two charges each"))):
        x0 = 0.25 + 5.3 * k
        rect(c, x0, 0.3, x0 + 5.0, 5.4, SALT_WATER, "muted", 0.8)
        words(c, x0 + 2.5, 6.45, title)
        words(c, x0 + 2.5, 5.95, sub, "mutedtext", size="footnotesize")
        box = (x0 + 0.5, 0.75, x0 + 4.5, 4.95)
        if k == 0:
            for i, (x, y) in enumerate(places(18, box, 0.86, seed=21)):
                ion(c, x, y, 0.26, i % 2 == 0)
        else:
            free = 4
            for i, (x, y) in enumerate(places(7 + free, (box[0] + 0.1, box[1] + 0.05, box[2] - 0.1, box[3] - 0.05), 1.05, seed=8)):
                if i < 7:
                    a = math.radians(50 * i + 20)
                    ion(c, x + 0.27 * math.cos(a), y + 0.27 * math.sin(a), 0.28, True, 2)
                    ion(c, x - 0.27 * math.cos(a), y - 0.27 * math.sin(a), 0.28, False, 2)
                else:
                    ion(c, x, y, 0.28, i % 2 == 0, 2)

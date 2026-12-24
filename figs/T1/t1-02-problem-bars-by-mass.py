"""T1, Chapter 2, the problem of the three bars. Shares by mass, with the molar masses."""

from _t1 import GREY, MASS, SUGAR, WATER, page, words
from _t1_02 import bar

from chb.figlib import FULL, figure

H = 2.3
BARS = (("A", 0.20, "helium 20", "4.00", GREY, "argon 80", "39.95", MASS), ("B", 0.30, "nitrogen 30", "28.01", MASS, "carbon dioxide 70", "44.01", GREY),
        ("C", 0.65, "sugar 65", "342.3", SUGAR, "water 35", "18.02", WATER))


@figure("t1-02-problem-bars-by-mass", size=(FULL, H), kind="graph",
        alt="Three bars of the same length with shares by mass in percent. A: helium 20, argon 80, molar masses 4.00 and 39.95. B: nitrogen 30, carbon dioxide 70, molar masses 28.01 and 44.01. C: sugar 65, water 35, molar masses 342.3 and 18.02.")
def way(c):
    page(c, FULL, H)
    x, w = 1.3, 11.6
    for k, (n, s, a, ma, ca, b, mb, cb) in enumerate(BARS):
        y = 4.65 - 1.75 * k
        words(c, 0.6, y + 0.4, n, size="large")
        bar(c, x, y, w, 0.8, [(s, ca, a), (1 - s, cb, b)])
        words(c, x + s * w / 2, y - 0.33, f"{ma} g/mol", colour="mutedtext")
        words(c, x + (1 + s) * w / 2, y - 0.33, f"{mb} g/mol", colour="mutedtext")
    words(c, x + w / 2, 0.3, "percent of the mass", colour="mutedtext")

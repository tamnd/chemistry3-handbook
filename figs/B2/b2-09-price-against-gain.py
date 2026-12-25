"""B2, Chapter 9: price against gain."""

from _b2_09 import BOOKS, INK, NITROGEN, amino, carbon, page, tint, tray, words
from chb.figlib import FULL, figure


@figure("b2-09-price-against-gain", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Two bars on one scale of ATP for one alanine. The upper bar is the gain, 13.5 from pyruvate and 2.7 from the tray of "
            "the amino group. The lower bar is the price of half a urea, 2.")
def price_against_gain(c):
    page(c, FULL, 2.0)
    q = lambda v: 2.3 + 0.6 * v
    y1, y0 = 3.2, 1.75
    for a, b, y, ink, t in ((0, 13.545, y1, BOOKS["carbon"], "from pyruvate: 13.5"), (13.545, 16.272, y1, BOOKS["electrons"], "2.7"), (0, 2, y0, NITROGEN, "2")):
        c.polygon([(q(a), y), (q(b), y), (q(b), y + 0.75), (q(a), y + 0.75)], fill=tint(ink, 0.7), color=ink, width=1.0)
        words(c, q((a + b) / 2), y + 0.37, t)
    words(c, 2.1, y1 + 0.37, "gain", pos="left")
    words(c, 2.1, y0 + 0.37, "price", pos="left")
    words(c, q(2.4), y0 + 0.37, "for half a urea, 12 % of the gain", NITROGEN, "right")
    words(c, q(16.27), y1 + 1.08, "the tray of the amino group", BOOKS["electrons"], "left")
    c.segment((q(0), 1.35), (q(18), 1.35), color=INK, width=0.9)
    for v in range(0, 19, 3):
        c.segment((q(v), 1.35), (q(v), 1.25), color=INK, width=0.8)
        words(c, q(v), 1.0, str(v))
    words(c, q(9), 0.5, "ATP for one alanine, computed")

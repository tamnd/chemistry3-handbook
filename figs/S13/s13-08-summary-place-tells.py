"""S13, Chapter 8, fig:men-summary-place-tells. From two rules to a place, from the place to a forecast, and back to the test."""

from _s13 import page
from _s13_tags import box, link

from chb.figlib import FULL, figure


@figure("s13-08-summary-place-tells", size=(FULL, 3.0), kind="drawing",
        alt="A map with boxes and arrows. Order along the row and like formulas in the column give a place in the table. The place has neighbours, and "
            "they give a forecast. A measurement tests the forecast: gallium, scandium and germanium passed, and three others were never found.")
def place(c):
    page(c, FULL, 3.0)
    a = box(c, 2.2, 6.2, 3.7, 1.3, ["order along", "the row"], colour="#1D4ED8")
    b = box(c, 2.2, 1.5, 3.7, 1.3, ["like formulas", "in the column"], colour="#A16207")
    p = box(c, 5.3, 3.85, 2.6, 1.3, ["a place in", "the table"], colour="#BE123C", strong=True)
    n = box(c, 8.9, 6.2, 2.9, 1.3, ["neighbours on", "four sides"], colour="#0F766E")
    f = box(c, 11.6, 3.85, 2.9, 1.3, ["a forecast", "with numbers"], colour="#0F766E")
    t = box(c, 8.9, 1.5, 2.9, 1.3, ["found", "and measured"], colour="#86198F")
    link(c, a, p)
    link(c, b, p)
    link(c, p, n)
    link(c, n, f)
    link(c, f, t)
    link(c, t, p, dash="dashed")

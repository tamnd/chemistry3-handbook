"""B2, Chapter 9: check which rises."""

from _b2_09 import GREY, NITROGEN, WRONG, level, page, words
from chb.figlib import FULL, figure


@figure("b2-09-check-which-rises", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Three vessels with levels and a dashed line for the healthy level. Citrulline stands many times above its line. "
            "Argininosuccinate and arginine stand below their lines.")
def check_which_rises(c):
    page(c, FULL, 1.95)
    for k, (t, s) in enumerate((("citrulline", 0.9), ("argininosuccinate", 0.04), ("arginine", 0.08))):
        level(c, 1.9 + 4.1 * k, 1.0, 1.5, 3.5, s, WRONG if s > 0.5 else NITROGEN, t, 0.2)
    words(c, 13.2, 2.05, "healthy level", GREY, "left")

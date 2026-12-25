"""B2, Chapter 9: price of urea."""

from _b2_09 import PHOSPHATE, page, phosphate, step, table
from chb.figlib import FULL, figure


@figure("b2-09-price-of-urea", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A table with the steps that use ATP. In step 1 one ATP becomes ADP and phosphate for making the acid ready, and one "
            "gives the phosphate of the parcel. In step 3 one ATP becomes AMP and two phosphates. The sums are three ATP and four "
            "bonds.")
def price_of_urea(c):
    page(c, FULL, 2.05)
    rows = [["step", "what for", "ATP becomes", "bonds"], ["1", "the acid is made ready", r"ADP + P$_\mathrm{i}$", "1"], ["1", "the phosphate of the parcel", "ADP", "1"],
            ["3", "aspartate is tied on", r"AMP + 2 P$_\mathrm{i}$", "2"], ["all", "one urea", "three ATP", "4"]]
    mid = table(c, 0.3, 4.9, [1.6, 5.2, 4.0, 2.0], rows, 0.85, colours={(4, 3): PHOSPHATE, (4, 2): PHOSPHATE})
    for k, n in ((1, 1), (2, 1), (3, 2), (4, 4)):
        for i in range(n):
            phosphate(c, 12.55 + 0.17 * (i % 2), mid[k] + (0.09 if n > 2 and i < 2 else -0.09 if n > 2 else 0), 0.07, "")

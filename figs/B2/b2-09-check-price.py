"""B2, Chapter 9: check price."""

from _b2_09 import PHOSPHATE, books, carbon, page, phosphate, words
from chb.figlib import FULL, figure


@figure("b2-09-check-price", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="A table with three books for two molecules of alanine that make one urea. Carbon, 6 atoms go in, and 5 carbon dioxide "
            "and 1 urea come out. Electrons, 12 pairs ride on 10 NADH and 2 FADH2 to oxygen. Phosphate, an empty place for the "
            "trays, plus 2 GTP, minus 4 for the urea, is an empty place.")
def check_price(c):
    page(c, FULL, 1.85)
    books(c, 0.3, 4.4, 12.8, {"carbon": ["6 C in two alanine", "5 CO₂ and 1 urea"], "electrons": ["12 pairs", r"on 10 NADH and 2 $\mathrm{FADH_2}$"],
                              "phosphate": ["", ""]}, ("goes in", "comes out"), 2.9, 0.75)
    y = 1.77
    words(c, 3.3, y, "trays", pos="right")
    for x in (4.95, 11.6):
        c.rounded_rect(x - 0.6, y - 0.27, x + 0.6, y + 0.27, 0.06, color=PHOSPHATE, width=1.2, fill="white")
    words(c, 5.8, y, "+ 2 from GTP − 4 for the urea =", pos="right")
    words(c, 12.35, y, "ATP", pos="right")

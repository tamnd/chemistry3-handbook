"""Q2, Chapter 1, fig:pln-paragraph. An invented methods paragraph."""
from _q2_01 import FULL, STRUT, card, figure, page, tint

TEXT = ("Methods.  All calculations were done with PySCF 2.15.1. The shapes", "of both molecules were optimized with B3LYP. The energy of the", "product is lower than that of the start by 6.2. The numbers are for",
        "25 °C in water.")


@figure("q2-01-problem-paragraph-with-holes", size=(FULL, 1.45), kind="drawing",
        alt="A paragraph on paper: Methods. All calculations were done with PySCF 2.15.1. The shapes of both molecules were optimized with B3LYP. The energy of the product is lower than that of the start by 6.2. The numbers are for 25 degrees Celsius in water.")
def paragraph(c):
    page(c, FULL, 1.45)
    card(c, 0.6, 0.25, 12.85, 3.35, color="muted", fill=tint("#D97706", 0.94))
    for i, words in enumerate(TEXT):
        c.text((1.05, 2.8 - 0.66 * i), STRUT + words, pos="right", gap=0)

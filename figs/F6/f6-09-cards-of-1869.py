"""F6, Chapter 9, fig:crd-cards. The 63 cards in the order of the weights of 1869. An orange corner is a question mark on the sheet."""

from _f6_09 import CARDS, DOUBTED, FULL, SLIP, SOFT, W, card, figure, page

assert len(CARDS) == 63 and len(DOUBTED) == 7


@figure("f6-09-cards-of-1869", size=(FULL, 2.75), aspect="auto", kind="periodic-table",
        alt="Seven rows of nine cards from hydrogen, 1, to bismuth, 210, in the order of the weights of 1869. An orange corner is on erbium 56, yttrium 60, indium 75.6, thorium 118, tellurium 128, gold 197 and bismuth 210.")
def cards(c):
    page(c, FULL, 2.75)
    w = (W - 0.1) / 9
    for n, r in enumerate(CARDS):
        s = r["symbol"]
        card(c, 0.05 + w * (n % 9 + 0.5), 6.48 - 0.99 * (n // 9), s, r["weight_1869"], w=w - 0.12, h=0.88, corner=s in DOUBTED, color=SLIP if s in DOUBTED else SOFT)

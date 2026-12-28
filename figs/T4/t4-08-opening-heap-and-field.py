"""T4, Chapter 8: a field, and the white hill behind it"""

from _t4_08 import arrow, BACK, FILL, ground, GYPSUM_INK, heap, house, IRON_INK, page, panel, PHOSPHATE_INK, says, tint, wheat, words, works

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-08-opening-heap-and-field", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A field of wheat in front. Behind it on the right a white-grey hill with steep sides and a flat top, with a small pond on it. In front of the hill a works with a chimney and a church, which is about as high as the hill. An arrow goes from the works to the field, with the word phosphorus, and a second, wider one goes up onto the hill, with the word gypsum.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.1, 2.0), (13.3, 2.0), (13.3, 6.6), (0.1, 6.6)], fill=tint("#2563A8", 0.93), color=None, layer=BACK)
    c.polygon([(0.1, 0.75), (13.3, 0.75), (13.3, 2.0), (0.1, 2.0)], fill=tint("#7C5A2E", 0.8), color=None, layer=BACK)
    heap(c, 6.7, 13.1, 2.0, 2.7, slope=0.55, pond=True)
    works(c, 4.7, 2.0, 0.95)
    # a church, for the size
    c.polygon([(8.0, 2.0), (8.8, 2.0), (8.8, 2.45), (8.0, 2.45)], fill="#ffffff", color="ink", width=0.8)
    c.polygon([(7.7, 2.0), (8.0, 2.0), (8.0, 3.3), (7.85, 4.35), (7.7, 3.3)], fill="#ffffff", color="ink", width=0.8)
    for k in range(3):
        house(c, 9.3 + 0.8 * k, 2.0, 0.6)
    for i in range(26):
        wheat(c, 0.35 + 0.5 * i, 0.85 + 0.12 * (i % 2), 0.75)
    arrow(c, [(4.6, 2.35), (3.2, 2.35), (2.2, 1.95)], colour=PHOSPHATE_INK, width=1.6)
    words(c, 2.6, 2.9, "phosphorus: to the field", colour=PHOSPHATE_INK)
    arrow(c, [(6.0, 3.3), (6.6, 5.2), (8.3, 5.2), (8.9, 4.8)], colour=GYPSUM_INK, width=3.0)
    words(c, 5.6, 5.75, "gypsum: three times as much, onto the hill", colour=GYPSUM_INK)
    says(c, 13.3, 0.35, "drawn, not to scale")

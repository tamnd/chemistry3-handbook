"""T1, Chapter 12, exercises. An offer for a box that takes heat back from an oven. The offer, the box and the firm are our invention."""

from _t1 import ENERGY, arrow, page
from _t1_12 import GREY, METAL, rect, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t1-12-problem-claim-of-a-seller", size=(FULL, H), kind="drawing",
        alt="A sheet of paper with an offer. Heat back from your oven. Saves up to 40 percent. Price: 18,000 euros. Pays for itself in 3 years. Beside the words is a drawing of an oven, a box on its chimney, and a wavy red arrow that goes from the box back to the oven.")
def way(c):
    page(c, FULL, H)
    rect(c, 1.6, 0.2, 11.9, 7.4, colour=GREY, fill="white")
    words(c, 6.75, 6.65, "Heat back from your oven")
    c.segment((2.1, 6.2), (11.4, 6.2), color=GREY, width=0.8)
    rect(c, 2.5, 1.2, 5.2, 3.4, colour=GREY, fill=tint(METAL, 0.6))
    rect(c, 2.85, 1.6, 4.4, 2.5, colour=GREY, fill=tint(ENERGY, 0.7))
    words(c, 3.65, 2.95, "oven")
    rect(c, 3.0, 3.4, 3.4, 4.3, colour=GREY, fill=tint(METAL, 0.4))
    rect(c, 2.5, 4.3, 3.9, 5.3, colour=GREY, fill=tint(METAL, 0.75))
    words(c, 3.2, 4.8, "box")
    arrow(c, [(3.95, 4.8), (4.75, 4.8), (4.75, 3.5)], "energy")
    for y, text in ((5.0, "saves up to 40 percent"), (3.6, "price: 18,000 euros"), (2.2, "pays for itself in 3 years")):
        c.circle((6.1, y), 0.08, color=GREY, fill=GREY)
        words(c, 6.4, y, text, pos="right", gap=0)

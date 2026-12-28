"""T6, Chapter 13, section 2. Three dead beds, cut into ten pieces."""

from _t6 import GREY, block, page, plot, says, words
from _t6_13 import LIVE

from chb.figlib import FULL, figure

H = 2.45


@figure("t6-13-profile-tells", size=(FULL, H), kind="graph",
        alt="Three bar charts of the activity in ten pieces of a bed, from the entrance on the left to the exit. Poison: the first four pieces are near zero, one is half dead and the rest is fresh. Sintering: the lowest bars are at the third and fourth piece, near the hot spot. Coke from the product: the bars fall steadily to the exit.")
def draw(c):
    page(c, FULL, H)
    beds = (("poison", (0.02, 0.02, 0.03, 0.06, 0.5, 0.95, 0.98, 0.98, 0.98, 0.98)), ("sintering", (0.8, 0.55, 0.32, 0.3, 0.42, 0.55, 0.66, 0.74, 0.8, 0.84)), ("coke from the product", (0.97, 0.94, 0.9, 0.84, 0.77, 0.69, 0.6, 0.51, 0.42, 0.33)))
    for k, (name, a) in enumerate(beds):
        x0 = 1.0 + 4.3 * k
        at = plot(c, (x0, 1.35, x0 + 3.4, 4.6), (0, 10), (0, 1), (), (0, 0.5, 1) if k == 0 else (), "", "activity" if k == 0 else "", grid=False)
        for i, v in enumerate(a):
            block(c, at, i + 0.08, i + 0.92, v, LIVE, share=0.35 if v > 0.5 else 0.7, width=0.9)
        words(c, x0 + 1.7, 5.05 if k else 5.05, name)
        c.arrow((x0 + 0.1, 0.95), (x0 + 3.3, 0.95), color=GREY, width=1.2)
        words(c, x0 + 1.7, 0.6, "way of the gas", colour="mutedtext")
    says(c, 13.35, 0.15, "model with invented numbers")

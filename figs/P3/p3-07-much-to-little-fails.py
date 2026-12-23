"""P3, Chapter 7, fig:pot-much-to-little-fails. Four cases in which matter goes to the richer place, or stays unequal."""

from _p3 import page
from _p3_07 import GIBBS, GREY, MATTER, broad, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
# where water, sugar, salt or oxygen is; what the school rule says; what happens. left and right in g for each litre
ROWS = (("water", "cold air at night", "dew on the grass", "0.01 g", "1000 g", "right"),
        ("sugar", "syrup of old honey", "sugar crystal in it", "less", "more", "right"),
        ("salt", "sea", "air above it", "35 g", "next to none", "none"),
        ("oxygen", "air", "lake below it", "0.27 g", "0.009 g", "none"))
assert round(8.47e-3 * 32.0, 2) == 0.27 and round(0.281e-3 * 32.0, 3) == 0.009


@figure("p3-07-much-to-little-fails", size=(FULL, 3.0), kind="drawing",
        alt="A table with four rows. Water goes from night air with 0.01 g in a litre to dew with 1000 g. Sugar goes from the "
            "syrup of old honey to the crystal, which has more. Salt stays in the sea although the air has next to none. Oxygen stays "
            "in balance between air with 0.27 g in a litre and lake water with 0.009 g.")
def fails(c):
    page(c, FULL, 3.0)
    words(c, (4.1, 7.25), "here, in one litre", color="mutedtext")
    words(c, (8.7, 7.25), "there, in one litre", color="mutedtext")
    words(c, (11.9, 7.25), "where $\\mu$ is lower", color="mutedtext")
    for k, (what, left, right, a, b, way) in enumerate(ROWS):
        y = 6.05 - 1.68 * k
        words(c, (0.25, y), what, pos="right", color=MATTER, gap=0)
        for x, t, amount, big in ((4.1, left, a, k > 1), (8.7, right, b, k < 2)):
            c.rounded_rect(x - 1.6, y - 0.62, x + 1.6, y + 0.62, 0.1, color=GREY, width=0.8, fill=tint(GREY, 0.7 if big else 0.95))
            words(c, (x, y + 0.24), t)
            words(c, (x, y - 0.24), amount, color="mutedtext")
        if way == "right":
            broad(c, (5.8, y), (7.0, y), 0.09, MATTER)
            words(c, (11.9, y), "there", color=GIBBS)
        else:
            c.segment((5.9, y + 0.09), (6.9, y + 0.09), width=0.9)
            c.segment((5.9, y - 0.09), (6.9, y - 0.09), width=0.9)
            words(c, (11.9, y), "nowhere: equal", color=GIBBS)

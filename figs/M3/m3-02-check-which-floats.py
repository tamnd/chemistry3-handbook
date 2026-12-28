"""M3, Chapter 2, Section 2.4. Three stones with their mass and their size."""

# names
from _m3 import CERAMIC, LINE, page, says, soft, words

from chb.figlib import FULL, figure, tint
# end

H = 1.9


@figure("m3-02-check-which-floats", size=(FULL, H), kind="drawing",
        alt="A table with three drawn stones. P has 60 grams and 100 cubic centimetres. Q has 120 grams and 100 cubic centimetres. R has 300 grams and 120 cubic centimetres.")
def draw(c):
    page(c, FULL, H)
    words(c, 2.3, 4.45, "stone", colour="mutedtext")
    words(c, 7.0, 4.45, "mass in g", colour="mutedtext")
    words(c, 11.0, 4.45, "size in cm³", colour="mutedtext")
    c.segment((0.6, 4.15), (12.9, 4.15), width=1.0)
    for k, (name, m, v, holes) in enumerate((("P", "60", "100", 7), ("Q", "120", "100", 4), ("R", "300", "120", 0))):
        y = 3.55 - 1.05 * k
        words(c, 1.3, y, name)
        r = 0.43 if k < 2 else 0.46
        shape = [(-1.3, -0.4), (-0.5, -1), (0.7, -0.9), (1.4, -0.2), (1.0, 0.8), (-0.1, 1), (-1.1, 0.6)]
        c.path([(2.9 + r * a, y + r * b) for a, b in soft(shape, closed=True)], closed=True, fill=tint(CERAMIC, 0.7), color=LINE, width=1.1)
        for a, b in ((-0.7, 0.1), (0.1, 0.5), (0.7, -0.1), (-0.1, -0.4), (0.4, 0.15), (-0.4, 0.45), (0.45, -0.5))[:holes]:
            c.circle((2.9 + r * a, y + r * b), 0.065 if k == 0 else 0.05, fill="#FFFFFF", color=LINE, width=0.6)
        words(c, 7.0, y, m)
        words(c, 11.0, y, v)
        c.segment((0.6, y - 0.52), (12.9, y - 0.52), color="light", width=0.8)
    says(c, 13.35, 0.3, "invented numbers, one solid with 2.50 g/cm³")

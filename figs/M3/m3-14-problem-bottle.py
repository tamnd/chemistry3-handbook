"""M3, Chapter 14, fig:las-problem-bottle. One litre in glass, in PET and in three cans; invented masses."""

from _m3_14 import (
    ALU,
    CERAMIC,
    FULL,
    METAL,
    POLYMER,
    card,
    figure,
    page,
    says,
    tint,
    words,
)


@figure("m3-14-problem-bottle", size=(FULL, 2.7), kind="drawing",
        alt="A bottle of glass of 0.50 kilograms, a bottle of PET of 28 grams, and three cans of aluminium of 39 grams together. Each of the three carries one litre.")
def bottle(c):
    page(c, FULL, 2.7)
    for k, (name, mass) in enumerate((("glass", "0.50 kg"), ("PET", "28 g"), ("three cans", "39 g together"))):
        x = 0.15 + 4.45 * k
        card(c, x, 0.75, x + 4.25, 6.7)
        words(c, x + 2.12, 1.65, rf"\textbf{{{name}}}")
        words(c, x + 2.12, 1.2, mass)
    for x, ink, wide, wall in ((2.27, CERAMIC, 0.72, 2.6), (6.72, POLYMER, 0.75, 1.1)):
        side = [(wide, 2.2), (wide, 4.4), (0.62 * wide, 5.0), (0.28, 5.4), (0.28, 6.1)]
        c.polygon([(x - u, v) for u, v in side] + [(x + u, v) for u, v in reversed(side)], color=ink, width=wall, fill=tint(ink, 0.88))
        c.polygon([(x - wide + 0.08, 2.28), (x + wide - 0.08, 2.28), (x + wide - 0.08, 4.35), (x - wide + 0.08, 4.35)], color=None, width=0, fill="#CFE3F7")
        c.polygon([(x - 0.33, 6.1), (x + 0.33, 6.1), (x + 0.33, 6.35), (x - 0.33, 6.35)], color=ink, width=1.0, fill=tint(ink, 0.3))
        words(c, x, 3.3, "1 L")
    for k in range(3):
        x = 10.0 + 1.17 * k
        c.polygon([(x - 0.4, 2.2), (x + 0.4, 2.2), (x + 0.48, 2.4), (x + 0.48, 4.0), (x + 0.36, 4.3), (x - 0.36, 4.3), (x - 0.48, 4.0), (x - 0.48, 2.4)], color=METAL, width=1.1, fill=tint(ALU, 0.45))
        words(c, x, 3.2, "1/3 L")
    says(c, 13.2, 0.35, "invented masses")

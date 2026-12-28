"""Q2, Chapter 11, fig:chg-summary. The chapter on one page: what the cloud gives without a rule, and what needs one."""

from _q2_11 import BACK, FIELD, FULL, GREY, HYBRID, SMALL, arrow, finer, np, page, plane, rect, spots, tint, words

from chb.figlib import figure


@figure("q2-11-summary-measured-or-chosen", size=(FULL, 2.9), kind="drawing",
        alt="In the middle a cloud with two nuclei. To the left three cards, dipole moment, potential and density, under the words no rule needed. To the right three cards, "
            "charge with rule, method and set, colour with wall and scale, and orbital with the turn.")
def fig(c):
    page(c, FULL, 2.9)
    x, y, g = plane()
    x, y, g = finer(x, y, np.log2(g))
    for n, k in ((-10, 0.93), (-8, 0.84), (-6, 0.74), (-4, 0.62), (-2, 0.5), (0, 0.35)):
        spots(c, x, y, g - n, tint(HYBRID, k), (6.25, 3.5), 0.52, layer=BACK)
    words(c, 6.7, 1.75, "one cloud")
    words(c, 2.15, 6.75, "no rule needed", color=HYBRID)
    words(c, 11.2, 6.75, "a rule, and its name", color=FIELD)
    for i, (a, b) in enumerate((("dipole moment", "gas in a field"), ("potential", "what a neighbour feels"), ("density", "X-rays"))):
        y0 = 4.55 - 2.1 * i
        rect(c, 0.1, y0, 4.2, y0 + 1.6, color=HYBRID, fill=HYBRID, k=0.92, width=1.0)
        words(c, 2.15, y0 + 1.06, a)
        words(c, 2.15, y0 + 0.5, b, size=SMALL)
        arrow(c, (5.0, 3.6 + 0.45 * (1 - i)), (4.35, y0 + 0.8), color=GREY, width=1.0)
    for i, (a, b) in enumerate((("charge of an atom", "rule, method, set"), ("colour of a wall", "method, set, wall, scale"), ("picture of an orbital", "which turn?"))):
        y0 = 4.55 - 2.1 * i
        rect(c, 8.95, y0, 13.4, y0 + 1.6, color=FIELD, fill=FIELD, k=0.92, width=1.0)
        words(c, 11.17, y0 + 1.06, a)
        words(c, 11.17, y0 + 0.5, b, size=SMALL)
        arrow(c, (8.15, 3.6 + 0.45 * (1 - i)), (8.8, y0 + 0.8), color=GREY, width=1.0)

"""A3, Chapter 9, fig:clm-summary. What moves a peak, what widens it, and what parts two of them."""

from _a3_09 import DISTURB, EXTRA, FIRST, SECOND, box, field, hills, lines, page, pl, span, spot, tint, words
from chb.figlib import FULL, figure

H = 3.5


@figure("a3-09-summary-column", size=(FULL, H), kind="drawing",
        alt="Three panels. In the first one a peak moves to the right when its substance sits longer. In the second one a narrow peak becomes a wide "
            "one, by many ways, wandering and slow change. In the third one a pair is parted by more plates, by another chemistry and by patience.")
def draw(c):
    page(c, FULL, H)
    data = (("what moves it", ["it sits longer", "in the grains"], FIRST, [(2.2, 0.28, 1.0), (6.2, 0.28, 1.0)]),
            ("what widens it", ["many ways,", "wandering,", "slow to let go"], DISTURB, [(4.2, 0.3, 1.0), (4.2, 1.05, 0.42)]),
            ("what parts two", ["more plates,", "another chemistry,", "patience"], EXTRA, [(3.2, 0.42, 0.9), (5.3, 0.42, 0.8)]))
    for k, (name, text, ink, peaks) in enumerate(data):
        x = 0.2 + 4.45 * k
        field(c, x + 0.03, 0.23, x + 4.13, 7.67, tint(ink, 0.95))
        box(c, x, 0.2, x + 4.16, 7.7, ink, None, 1.1)
        words(c, x + 2.08, 8.2, name, ink)
        f = pl.Frame(c, (0, 8.4), (0, 1.3), box=(x + 0.2, 3.4, x + 3.96, 7.2))
        for j, (m, s, h) in enumerate(peaks):
            hills(c, f, (0, 8.4), [(m, s, h, 0, (FIRST, SECOND)[j if k == 2 else 0])], width=1.4,
                  k=(0.8, 0.5)[j] if k < 2 else 0.6, dash="dashed" if k < 2 and j == 0 else "solid")
        if k == 0:
            c.arrow(spot(f, 2.9, 0.6), spot(f, 5.4, 0.6), color="ink", width=1.4)
        elif k == 1:
            c.arrow(spot(f, 3.6, 0.25), spot(f, 2.3, 0.25), color="ink", width=1.3)
            c.arrow(spot(f, 4.8, 0.25), spot(f, 6.1, 0.25), color="ink", width=1.3)
        else:
            span(c, spot(f, 3.2, 1.08), spot(f, 5.3, 1.08), "ink", 1.2)
        lines(c, x + 2.08, 2.5, text, step=0.6)

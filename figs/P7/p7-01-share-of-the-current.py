"""P7, Chapter 1, fig:mob-share-of-the-current. Two rows of ions, a line in the middle, and a count."""

from _p7 import STRUT, WATER, ion, page, tint

from chb.figlib import BACK, FULL, figure

HALF, PLUS, MINUS = 7, 4, 1             # places on each side of the line; how far each row moves
assert PLUS / (PLUS + MINUS) == 0.8


def rows_at(plus, minus):
    """The places of both rows as (place, started left of the line), after the shifts. New ions come in at the ends."""
    places = range(-HALF, HALF)
    return [(k, k - plus < 0) for k in places], [(k, k + minus < 0) for k in places]


UP, DOWN = rows_at(PLUS, MINUS)
assert sum(1 for k, left in UP if left and k >= 0) == PLUS and sum(1 for k, left in DOWN if not left and k < 0) == MINUS


@figure("p7-01-share-of-the-current", size=(FULL, 2.9), kind="particles",
        alt="Two pictures of a row of plus ions above a row of minus ions with a dashed line through the middle. Before: the ions "
            "that start on the left of the line are full, those on the right are light. After: four full plus ions stand on the "
            "right of the line, and one light minus ion stands on its left.")
def share(c):
    page(c, FULL, 2.9)
    m, step = 7.0, 0.82
    for y, shift, words in ((5.35, (0, 0), "before"), (1.75, (PLUS, MINUS), "after")):
        c.path([(m - HALF * step, y - 0.8), (m + HALF * step, y - 0.8), (m + HALF * step, y + 0.8), (m - HALF * step, y + 0.8)],
               closed=True, color=None, fill=tint(WATER, 0.9), layer=BACK)
        c.segment((m, y - 1.1), (m, y + 1.1), dash="dashed", width=1.0)
        c.text((0.05, y), STRUT + words, pos="right", gap=0)
        for row, sign, dy in zip(rows_at(*shift), (1, -1), (0.38, -0.38), strict=True):
            for k, left in row:
                ion(c, m + (k + 0.5) * step, y + dy, sign, 0.24, light=not left)
    c.path([(m + 0.08, 2.42), (m + 0.08, 2.72), (m + PLUS * step - 0.08, 2.72), (m + PLUS * step - 0.08, 2.42)], width=0.8)
    c.text((m + PLUS * step / 2, 2.8), STRUT + "4 plus came over", pos="above", gap=0)
    c.path([(m - 0.08, 1.08), (m - 0.08, 0.78), (m - step + 0.08, 0.78), (m - step + 0.08, 1.08)], width=0.8)
    c.text((m - step / 2, 0.7), STRUT + "1 minus came over", pos="below", gap=0)

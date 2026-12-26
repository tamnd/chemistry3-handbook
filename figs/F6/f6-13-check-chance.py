"""F6, Chapter 13, fig:nmt-check-chance. Check question: all ways to pick three of six mice."""

from itertools import combinations

from _f6_13 import FULL, GREY, MARK, SLIP, SOFT, box, figure, page, tint

WAYS = list(combinations(range(6), 3))
assert len(WAYS) == 20


@figure("f6-13-check-chance", size=(FULL, 1.2), aspect="auto", kind="story",
        alt="Twenty small tiles in two rows of ten. Each tile has six dots in two rows of three, and three of them are filled. Only in one tile, with an orange frame, are the three upper dots filled.")
def tiles(c):
    page(c, FULL, 1.2)
    for n, way in enumerate(WAYS):
        x, y = 0.2 + 1.32 * (n % 10), 1.65 - 1.45 * (n // 10)
        hit = n == 0
        box(c, x, y, x + 1.15, y + 1.2, SLIP if hit else SOFT, tint(SLIP, 0.85) if hit else "white", 2.0 if hit else 0.8, r=0.06)
        for m in range(6):
            on = m in way
            c.circle((x + 0.255 + 0.32 * (m % 3), y + (0.83 if m < 3 else 0.37)), 0.11, n=18, color=MARK if on else GREY, fill=MARK if on else "white", width=0.9)

"""F6, Chapter 13, fig:nmt-shuffle. The seventy ways to give the powder to four of eight mice. The still picture of shuffle-the-mice."""

from itertools import combinations

from _f6_13 import FULL, GREY, MARK, SLIP, SOFT, bold, box, figure, page, say, tint

WAYS = list(combinations(range(8), 4))
assert len(WAYS) == 70 and WAYS[0] == (0, 1, 2, 3)


@figure("f6-13-shuffle-the-mice", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Seventy small tiles in five rows of fourteen. Each tile has eight dots in two rows of four. The upper four are the tough mice. In each tile four other dots are filled, for the powder. Only in one tile, with an orange frame, are "
            "all four upper dots filled.")
def tiles(c):
    page(c, FULL, 2.95)
    for n, way in enumerate(WAYS):
        x, y = 0.05 + 0.957 * (n % 14), 6.55 - 1.05 * (n // 14)
        hit = n == 0
        box(c, x, y, x + 0.86, y + 0.85, SLIP if hit else SOFT, tint(SLIP, 0.85) if hit else "white", 2.0 if hit else 0.7, r=0.05)
        for m in range(8):
            on = m in way
            c.circle((x + 0.16 + 0.18 * (m % 4), y + (0.6 if m < 4 else 0.25)), 0.068, n=14, color=MARK if on else GREY, fill=MARK if on else "white", width=0.7)
    c.circle((0.35, 1.65), 0.09, n=16, color=MARK, fill=MARK, width=0.7)
    say(c, 0.6, 1.65, "this mouse gets the powder", pos="right")
    c.circle((6.05, 1.65), 0.09, n=16, color=GREY, fill="white", width=0.7)
    say(c, 6.3, 1.65, "no powder", pos="right")
    say(c, 0.2, 1.1, "Upper row of each tile: the four mice that would live anyhow. Lower row: the four that would not.", pos="right")
    say(c, 0.2, 0.55, bold("Orange:") + " the pattern of the 25th of May, one tile in seventy", pos="right", color=SLIP)

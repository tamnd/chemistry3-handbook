"""S15, Chapter 4, fig:kar-atom-is-the-smallest-share. The parts of the sentence of 1858 beside pieces of 12."""

from _s15 import MARK, STRUT, page
from _s15_04 import SHARE, num

from chb.figlib import FULL, figure, tint

ROWS = (("carbon monoxide", 1), ("ethylene", 2), ("propylene", 3), ("diethyl ether", 4))
assert all(SHARE[g]["C"] == 12 * n for g, n in ROWS)


@figure("s15-04-atom-is-the-smallest-share", size=(FULL, 2.2), kind="drawing",
        alt="On the left three parts of the sentence: different quantities of the same element, whole multiples, always entire. On the right rows of equal blocks: 1 block or 12 in carbon monoxide, 2 blocks or 24 in ethylene, 3 blocks or 36 in propylene, 4 blocks or 48 in ether. "
            "The single block has a strong border and the words: one atom.")
def smallest(c):
    page(c, FULL, 2.2)
    for y, t in ((4.75, "different quantities"), (4.33, "of the same element"), (3.05, "whole multiples of"), (2.63, "one and the same quantity"), (1.35, "always entire:"), (0.93, "an atom")):
        c.text((0.2, y), STRUT + t, pos="right", color=MARK)
    x0, a = 7.9, 1.05
    for i, (g, n) in enumerate(ROWS):
        y = 4.75 - 1.05 * i
        c.text((x0 - 0.2, y), STRUT + ("ether" if g == "diethyl ether" else g), pos="left")
        for p in range(n):
            c.rounded_rect(x0 + a * p, y - 0.32, x0 + a * (p + 1), y + 0.32, 0.03, width=1.8 if n == 1 else 0.8, color=MARK, fill=tint(MARK, 0.35 if n == 1 else 0.7))
        c.text((x0 + a * n + 0.15, y), STRUT + (f"{num(SHARE[g]['C'])}: one atom" if n == 1 else f"{n} × 12 = {num(SHARE[g]['C'])}"), pos="right")

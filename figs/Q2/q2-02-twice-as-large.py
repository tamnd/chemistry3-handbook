"""Q2, Chapter 2, fig:lev-twice. The time for twice the size with four powers, as areas."""
from _q2_02 import FULL, HF, HYBRID, SLOPE, STRUT, WAVE, bar, figure, lines, math, page


@figure("q2-02-twice-as-large", size=(FULL, 2.75), kind="drawing",
        alt="Five squares whose areas stand for times: 1 for the small molecule, then 8, 16, 32 and 128 for a molecule of twice the size with the powers 3, 4, 5 and 7. The last square is by far the largest.")
def squares(c):
    page(c, FULL, 2.75)
    s, x = 0.41, 0.35
    for n, colour, words in ((1, HF, ("size", "1")), (8, SLOPE, ("PBE", "power 3")), (16, HYBRID, ("B3LYP", "power 4")), (32, WAVE, ("MP2", "power 5")), (128, WAVE, ("CCSD(T)", "power 7"))):
        side = s * math.sqrt(n)
        width = max(side, 1.15)
        mid = x + width / 2
        bar(c, mid - side / 2, 1.35, mid + side / 2, 1.35 + side, colour, k=0.6)
        lines(c, mid, 0.85, *words, color=colour)
        c.text((mid, 1.35 + side + 0.3), STRUT + (f"{n} times" if n > 1 else "1"))
        x += width + 0.55

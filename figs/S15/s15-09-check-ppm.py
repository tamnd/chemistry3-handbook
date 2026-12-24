"""S15, Chapter 9, fig:mlr-check-ppm. Three invented labels for fluoride in three units."""

from _s15 import WATER, page
from _s15_09 import words

from chb.figlib import FULL, figure, tint

CARDS = [("Water A", "1.2 mg/L", 1.2), ("Water B", "0.9 ppm", 0.9), ("Water C", r"0.0003\,\%", 0.0003e4)]
assert max(CARDS, key=lambda r: r[2])[0] == "Water C"


@figure("s15-09-check-ppm", size=(FULL, 1.35), kind="drawing",
        alt="Three labels. Water A: fluoride 1.2 mg/L. Water B: fluoride 0.9 ppm. Water C: fluoride 0.0003 percent.")
def f(c):
    page(c, FULL, 1.35)
    for i, (name, value, _) in enumerate(CARDS):
        x = 2.25 + 4.42 * i
        c.rounded_rect(x - 1.9, 0.3, x + 1.9, 3.1, 0.12, width=1.0, fill=tint(WATER, 0.93))
        words(c, x, 2.6, name)
        c.segment((x - 1.5, 2.2), (x + 1.5, 2.2), color="muted", width=0.7)
        words(c, x, 1.7, "fluoride")
        words(c, x, 0.95, value, size="large")

"""S14, Chapter 4, fig:shr-odd-one-out. NO has 11 electrons: oxygen counts eight and nitrogen seven."""

from _s14_04 import BAD, Dots, draw, page, words
from chb.figlib import WIDE, figure

NO = Dots([("N", 0, 0), ("O", 1, 0)], {(0, 1): 2}, [3, 4])
assert NO.brought == NO.drawn == 11 and (NO.around(0), NO.around(1)) == (7, 8)


@figure("s14-04-odd-one-out", size=(WIDE, 1.3), kind="drawing",
        alt="N and O with two lines. Oxygen has two lone pairs. Nitrogen has one lone pair and one single electron in another colour. "
            "Under N stands 7, and under O stands 8.")
def odd(c):
    page(c, WIDE, 1.3)
    place = draw(c, NO, (4.7, 2.1), bond=1.4, angles={0: [215, 125], 1: [45, 315]})
    for p, n in zip(place, (7, 8), strict=True):
        words(c, (p[0], 1.15), str(n), colour=BAD if n == 7 else "ink")
    c.arrow((3.3, 2.75), (4.35, 2.4), color=BAD, width=1.0)
    words(c, (3.2, 2.85), "no partner", colour=BAD, size="footnotesize", pos="left")
    words(c, (5.4, 0.4), "5 + 6 = 11 electrons", colour="muted", size="footnotesize")

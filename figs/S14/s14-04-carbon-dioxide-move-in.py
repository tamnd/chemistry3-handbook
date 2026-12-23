"""S14, Chapter 4, fig:shr-carbon-dioxide-move-in. From O-C-O with four electrons at carbon to O=C=O."""

from _s14_04 import BAD, CO2, MARK, Dots, draw, hop, page, words
from chb.figlib import FULL, figure

FIRST = Dots([("O", 0, 0), ("C", 1, 0), ("O", 2, 0)], {(0, 1): 1, (1, 2): 1}, [6, 0, 6])
assert FIRST.drawn == CO2.drawn == 16 and FIRST.around(1) == 4 and CO2.full


@figure("s14-04-carbon-dioxide-move-in", size=(FULL, 1.45), kind="drawing",
        alt="Left, O, C and O with one line on each side and three lone pairs on each O: the counts are 8, 4 and 8. One lone pair of each "
            "O goes in. Right, two lines on each side and two lone pairs on each O: 8, 8 and 8.")
def move_in(c):
    page(c, FULL, 1.45)
    y, s = 2.0, 1.25
    a = draw(c, FIRST, (1.7, y), bond=s, angles={0: [270, 180, 90], 2: [270, 0, 90]}, new_lone={0: 1, 2: 1}, bad=(1,))
    for x, k in ((1.7, 1), (1.7 + 2 * s, -1)):
        hop(c, (x + 0.05 * k, y + 0.42), (x + 0.62 * k, y + 0.1))
    b = draw(c, CO2, (9.05, y), bond=s, angles={0: [125, 235], 2: [55, 305]}, new={(0, 1): 1, (1, 2): 1})
    c.arrow((6.0, y), (7.4, y), color=MARK, width=1.2)
    for place, d in ((a, FIRST), (b, CO2)):
        for i, p in enumerate(place):
            n = d.around(i)
            words(c, (p[0], 0.85), str(n), colour="ink" if n == 8 else BAD)
        words(c, (place[1][0], 0.3), "16 electrons", colour="muted", size="footnotesize")

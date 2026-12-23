"""S14, Chapter 4, fig:shr-oxygen-needs-two. O2 with one shared pair, and with the lone pair that has moved in."""

from _s14_04 import BAD, MARK, O2, Dots, draw, hop, page, words
from chb.figlib import WIDE, figure

FIRST = Dots([("O", 0, 0), ("O", 1, 0)], {(0, 1): 1}, [6, 4])
assert FIRST.drawn == O2.drawn == 12 and (FIRST.around(0), FIRST.around(1)) == (8, 6) and O2.full


@figure("s14-04-oxygen-needs-two", size=(WIDE, 1.45), kind="drawing",
        alt="Left, O and O with one line, three lone pairs on the left atom and two on the right: the counts are 8 and 6. A curved "
            "line shows one lone pair of the left atom going between the atoms. Right, O and O with two lines: 8 and 8.")
def needs_two(c):
    page(c, WIDE, 1.45)
    y = 2.0
    a = draw(c, FIRST, (1.9, y), bond=1.25, angles={0: [270, 180, 90], 1: [90, 270]}, new_lone={0: 1}, bad=(1,))
    hop(c, (1.95, y + 0.42), (2.52, y + 0.1))
    b = draw(c, O2, (7.35, y), bond=1.25, angles={0: [135, 225], 1: [45, 315]}, new={(0, 1): 1})
    c.arrow((4.6, y), (5.9, y), color=MARK, width=1.2)
    for place, d in ((a, FIRST), (b, O2)):
        for i, p in enumerate(place):
            n = d.around(i)
            words(c, (p[0], 0.85), str(n), colour="ink" if n == 8 else BAD)
    words(c, (2.52, 0.3), "one shared pair", colour="muted", size="footnotesize")
    words(c, (7.97, 0.3), "two shared pairs", colour="muted", size="footnotesize")

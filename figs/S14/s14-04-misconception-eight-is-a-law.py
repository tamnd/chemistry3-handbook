"""S14, Chapter 4, fig:shr-misconception-eight-is-a-law. A drawing with ten electrons that is no longer NO, and NO with eleven."""

from _s14_04 import BAD, CO, MARK, Dots, draw, page, words
from chb.figlib import WIDE, figure

TEN = Dots([("N", 0, 0), ("O", 1, 0)], {(0, 1): 3}, [2, 2])
NO = Dots([("N", 0, 0), ("O", 1, 0)], {(0, 1): 2}, [3, 4])
assert TEN.brought == 11 and TEN.drawn == CO.drawn == 10 and TEN.around(0) == TEN.around(1) == 8 and NO.drawn == 11


@figure("s14-04-misconception-eight-is-a-law", size=(WIDE, 1.6), kind="drawing",
        alt="Left, with a cross: N and O with three lines and one lone pair each, 10 electrons, and one electron beside a waste bin. "
            "Right, with a hook: N and O with two lines, seven around N and eight around O, 11 electrons.")
def law(c):
    page(c, WIDE, 1.6)
    y = 2.55
    draw(c, TEN, (1.6, y), bond=1.2)
    draw(c, NO, (7.6, y), bond=1.2, angles={0: [215, 125], 1: [45, 315]})
    x, b = 4.35, 1.95
    c.path([(x - 0.3, b + 0.6), (x - 0.2, b), (x + 0.2, b), (x + 0.3, b + 0.6)], color="muted", width=1.2)
    for u in (-0.1, 0.1):
        c.segment((x + 1.3 * u, b + 0.5), (x + u, b + 0.1), color="muted", width=0.7)
    c.circle((x, b + 0.95), 0.07, color=BAD, fill=BAD, width=0.3)
    c.arrow((x, b + 0.83), (x, b + 0.5), color=BAD, width=1.0)
    for u, n, t, good in ((2.2, "10 electrons", "8 and 8, but not NO", False), (8.2, "11 electrons", "7 and 8, and this is NO", True)):
        words(c, (u, 1.3), n)
        words(c, (u, 0.6), t, colour=MARK if good else BAD, size="footnotesize")
    c.segment((1.35, 0.95 + 2.35), (1.6, 0.95 + 2.6), color=BAD, width=1.8)
    c.segment((1.6, 0.95 + 2.35), (1.35, 0.95 + 2.6), color=BAD, width=1.8)
    c.path([(7.3, 3.42), (7.4, 3.3), (7.62, 3.6)], color=MARK, width=1.8)

"""B3, Chapter 4, fig:rpl-three-views. A tube with bands (2.0 generations: half in the middle, half light), two helices with one old and one new strand each, and the product of three shares (Fijalkowska 2012)."""

from _b3 import GREY, page
from _b3_01 import panel, words
from _b3_04 import NEW, OLD, half, level, light, tube, twist
from chb.figlib import FULL, figure


@figure("b3-04-three-views-copying", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a tube with two bands of DNA. The molecules: two double helices, each with one dark and one pale strand. On paper: three gates let one in 100,000, one in 100 and one in 1000 pass, and the product is ten to the power minus ten.")
def three_views(c):
    page(c, FULL, 2.9)
    for a, b, title in ((0.1, 3.9, "for the eye"), (4.1, 8.4, "the molecules"), (8.6, 13.4, "on paper")):
        panel(c, a, 0.15, b, 7.2, GREY, 0.96)
        words(c, (a + b) / 2, 6.8, title)
    tube(c, 1.0, 0.6, 1.1, 5.5, {0: light(2), 0.5: half(2)}, 0.3)
    words(c, 1.75, level(0.6, 5.5, 0), "light", "right")
    words(c, 1.75, level(0.6, 5.5, 0.5), "half and half", "right")
    for x in (5.3, 7.2):
        twist(c, x, 1.35, 4.8, 0.55, OLD, NEW, 2.0, 3.2)
    words(c, 6.25, 0.75, "old: dark, new: pale")
    for k, (share, name) in enumerate((("$10^{-5}$", "the pocket"), ("$10^{-2}$", "the second look"), ("$10^{-3}$", "the repair"))):
        y = 5.75 - 1.0 * k
        c.rounded_rect(8.9, y - 0.33, 10.5, y + 0.33, 0.1, fill="white", color=GREY, width=0.9)
        words(c, 9.7, y, share)
        words(c, 10.7, y, name, "right")
        if k:
            words(c, 9.7, y + 0.5, r"$\times$")
    c.segment((8.9, 3.0), (13.1, 3.0), color=GREY, width=0.9)
    words(c, 9.7, 2.45, "$10^{-10}$")
    words(c, 10.7, 2.45, "all three", "right")
    words(c, 11.0, 1.35, "one wrong letter")
    words(c, 11.0, 0.85, "in ten billion")

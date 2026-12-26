"""A3, Chapter 1, fig:ins-lab-blur. One field with half of its width white: sharp, sharp and then averaged by a program, and blurred by the lens.
The ink gives back 5 percent, and the white field has the value 230."""

from _a3 import STRUT, page
from _a3_01 import grey, share, value
from _a3_01_lab import stripes
from chb.figlib import FULL, figure

COLOURS = "real"
WHITE = share(230)
DARK, LIGHT = value(0.05 * WHITE), 230
PROGRAM, LENS = (DARK + LIGHT) / 2, value(0.525 * WHITE)


@figure("a3-01-lab-stripes-blurred", size=(FULL, 2.15), kind="drawing",
        alt="Three squares. Left: sharp stripes with the values 56 and 230. Middle: a program takes the mean of these values, and an even grey with 143 comes out. "
            "Right: the lens blurs the stripes and adds their light, and a brighter grey with 173 comes out.")
def blur(c):
    page(c, FULL, 2.15)
    y, h = 1.55, 3.0
    stripes(c, 0.4, y, h, 0.5, ink=grey(DARK), paper=grey(LIGHT))
    for x, v in ((5.13, PROGRAM), (9.86, LENS)):
        c.polygon([(x, y), (x + 3.2, y), (x + 3.2, y + h), (x, y + h)], fill=grey(v), color="#9CA3AF", width=0.4)
    for x, head, a in ((2.0, "in sharp focus", f"values {DARK:.0f} and {LIGHT}"), (6.73, "a program adds the values", f"value {PROGRAM:.0f}"),
                       (11.46, "the lens adds the light", f"value {LENS:.0f}")):
        c.text((x, y + h + 0.4), STRUT + head)
        c.text((x, y - 0.4), STRUT + a)
    c.text((9.1, 0.35), STRUT + "the same field, half of its width white", color="mutedtext")

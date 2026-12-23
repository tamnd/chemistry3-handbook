"""S14, Chapter 5, fig:une-equal-and-unequal. A pair in the middle of two equal atoms, and a pair that leans."""

from _s14_05 import SHARED, dots, page, rule, words
from chb.figlib import FILL, WIDE, elements, figure, tint


def two(c, x, y, a, b, ra, rb, far, at, seed):
    """Two atoms as pale discs with their letters, and the places of the shared pair with its middle at `at` from the left atom."""
    p, q = x - far / 2, x + far / 2
    for u, r, s in ((p, ra, a), (q, rb, b)):
        c.circle((u, y), r, fill=tint("#" + elements.element(s).fill, 0.72) if s != "H" else tint("#9CA3AF", 0.85), color=None, layer=FILL)
        c.circle((u, y), r, color="muted", width=0.8)
        c.point((u, y), r=1.6)
        c.label((u, y - r), rf"\mathrm{{{s}}}", pos="below", gap=3)
    dots(c, p + at * far, y, 0.27, 90, seed, high=0.24)
    c.segment((x, y - 0.75), (x, y + 0.75), color="muted", width=0.7, dash="dashed")


@figure("s14-05-equal-and-unequal", size=(WIDE, 1.75), kind="drawing",
        alt="Left, two chlorine atoms of one size, and a cloud of dots for the shared pair on the dashed middle line. Right, a small hydrogen atom and a "
            "large chlorine atom, and the cloud of dots lies between the middle line and the chlorine nucleus.")
def leans(c):
    page(c, WIDE, 1.75)
    two(c, 2.75, 2.45, "Cl", "Cl", 1.1, 1.1, 1.9, 0.5, 5)
    two(c, 8.0, 2.45, "H", "Cl", 0.66, 1.1, 1.6, 0.68, 5)
    words(c, (2.75, 0.4), "equal: in the middle", size="footnotesize", colour=SHARED)
    words(c, (8.0, 0.4), "unequal: it leans", size="footnotesize", colour=SHARED)
    rule(c, 5.55, 0.3, 4.1)

"""S14, Chapter 3, fig:brg-summary. The way of the rays and the way of the balance, and the place where they meet."""

from itertools import pairwise

from _s14_03 import MARK, RAY, STEEL, STRUT, page
from _s14_tags import box, link

from chb.figlib import FULL, figure


@figure("s14-03-summary-angle-to-box", size=(FULL, 3.2), kind="map",
        alt="Two columns of boxes. Left, the rays: the angle of a peak, then the distance of the layers, then the edge of the box, then the computed density. Right, the balance: a piece of salt, then its mass and its volume, then the weighed density. Arrows from both columns meet at the bottom in one box: the two numbers agree, and the box fits.")
def summary(c):
    page(c, FULL, 3.2)
    c.text((3.4, 7.75), STRUT + "the rays", color=RAY)
    c.text((10.2, 7.75), STRUT + "the balance", color=STEEL)
    left = [box(c, 3.4, y, 4.3, 0.75, t, RAY, math_label=True) for y, t in (
        (7.0, r"\text{the angle of a peak, }\theta"), (5.45, r"\text{the distance of the layers, }d"), (3.9, r"\text{the edge of the box}"), (2.35, r"\text{computed: }2.16\ \mathrm{g/cm^{3}}"))]
    right = [box(c, 10.2, y, 4.3, 0.75, t, STEEL, math_label=True) for y, t in (
        (7.0, r"\text{a piece of salt}"), (4.67, r"\text{its mass and its volume}"), (2.35, r"\text{weighed: }2.17\ \mathrm{g/cm^{3}}"))]
    for a, b, words in zip(left, left[1:], (r"$n\lambda = 2d\sin\theta$", "two layers for one edge", "four pairs in the box"), strict=False):
        link(c, a, b)
        y = (a[1] + b[1]) / 2
        if words.startswith("$"):
            c.label((3.6, y), words.strip("$"), pos="right", gap=0)
        else:
            c.text((3.6, y), STRUT + words, pos="right", gap=0)
    for a, b in pairwise(right):
        link(c, a, b)
    end = box(c, 6.8, 0.65, 5.4, 0.8, "they agree: the box fits", MARK, strong=True)
    link(c, left[-1], end)
    link(c, right[-1], end)

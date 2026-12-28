"""P8, Chapter 8: two, ten and sixty molecules, with the wet part of each tail in blue."""

from _p8_08 import BACK, FULL, HEAD, TAIL, WATER, figure, head, page, polar, tint, words
from _p8_ball import WET, chain


def member(c, p, a, length, wet, r=0.13):
    """A surfactant with its head at p. The first part `wet` of the tail, from the head on, is blue and drawn thicker."""
    pts = chain(polar(p, a, 0.9 * r), a, length, 12, 0.05)
    k = round(12 * wet)
    if k:
        c.path(pts[:k + 1], color=WET, width=2.4)
    if k < 12:
        c.path(pts[k:], color=TAIL, width=1.1)
    head(c, p, r)


@figure("p8-08-why-a-switch", size=(FULL, 2.9), kind="particles",
        alt="Three groups in water, cut open. Two tails side by side: nearly the whole length is blue, which means wet. Ten in a loose "
            "ring: more than half of each tail is blue. A large ball for sixty: only the first piece beside the head is blue, and the "
            "inside is dry.")
def switch(c):
    page(c, FULL, 2.9)
    c.path([(0.1, 1.05), (13.36, 1.05), (13.36, 6.35), (0.1, 6.35)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    for y, a in ((3.95, 0), (3.6, 0)):
        member(c, (1.35, y), a, 1.25, 0.84)
    for k in range(5):
        a = 90 + 72 * k
        member(c, polar((5.6, 3.7), a, 1.35), a + 180, 1.2, 0.58)
    for k in range(20):
        a = 90 + 18 * k
        member(c, polar((10.7, 3.7), a, 2.05), a + 180, 1.75 if k % 2 else 1.2, 0.17 if k % 2 else 0.25)
    for x, what, how in ((1.95, "two", "nearly all wet"), (5.6, "ten, five of them in the cut", "more than half wet"), (10.7, "sixty, twenty in the cut", "a dry inside")):
        words(c, x, 6.75, what)
        words(c, x, 0.55, how)
    assert HEAD

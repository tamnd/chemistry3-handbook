"""O2, Chapter 5, fig:acy-share-of-ester. The share of ester against the parts of alcohol, for K = 4 and K = 1, with old measurements."""

import math

from _o2_05 import np, page, words

from chb.figlib import FULL, MARK, figure

H = 3.0
OLD = ((0.18, 0.171), (0.33, 0.293), (0.50, 0.414), (1.00, 0.667), (2.00, 0.858), (8.00, 0.966))          # Nernst 1904, p. 449: parts of alcohol, share


def ester(n, k):
    """The share x with x * x = k * (1 - x) * (n - x)."""
    if k == 1:
        return n / (1 + n)
    b = k * (1 + n)
    return (b - math.sqrt(b * b - 4 * (k - 1) * k * n)) / (2 * (k - 1))


@figure("o2-05-share-of-ester", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of acid that becomes ester against the parts of alcohol from 0 to 10. The upper line, for a constant of 4, goes through 0.67 at one part, 0.85 at two "
            "parts and 0.97 at eight parts. The lower line, for a constant of 1, goes through 0.5 at one part and 0.91 at ten parts. Six dots of old measurements lie close "
            "to the upper line.")
def curves(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.4, 11.3, 1.1, 6.6

    def at(n, v):
        return x0 + (x1 - x0) * n / 10, y0 + (y1 - y0) * v
    for v in (0, 0.25, 0.5, 0.75, 1):
        c.segment(at(0, v), at(10, v), color="light", width=0.5)
        words(c, x0 - 0.15, at(0, v)[1], f"{v:g}", pos="left")
    for n in range(0, 11, 2):
        c.segment((at(n, 0)[0], y0), (at(n, 0)[0], y0 - 0.1), width=0.6)
        words(c, at(n, 0)[0], y0 - 0.36, str(n))
    c.path([(x0, y0), (x1 + 0.3, y0)], width=0.6, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.4)], width=0.6, arrow="->")
    words(c, x1, 0.25, "parts of alcohol for one part of acid", pos="left")
    words(c, x0 + 0.15, y1 + 0.38, "share of the acid that becomes ester", pos="right")
    for k, ink in ((4, "#0F6868"), (1, "#B45309")):
        c.curve([at(n, ester(n, k)) for n in np.linspace(0, 10, 301)], color=ink, width=1.6)
        words(c, x1 + 0.2, at(10, ester(10, k))[1], f"$K = {k}$", ink, "right")
    for n, v in OLD:
        assert abs(ester(n, 4) - v) < 0.02
        c.circle(at(n, v), 0.085, n=32, fill="white", color="ink", width=1.2, layer=MARK)
    words(c, *at(1.75, 0.4), "2/3 from equal parts", "muted", "right")
    c.segment(at(1.7, 0.43), at(1.05, 0.64), color="muted", width=0.6)
    c.circle(at(5.6, 0.3), 0.085, n=32, fill="white", color="ink", width=1.2)
    words(c, *at(5.8, 0.3), "measured, printed in 1904", pos="right")

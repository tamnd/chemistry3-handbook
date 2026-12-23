"""A1, Chapter 13, fig:ubg-path. Three titrations carry the number of a certificate into a tablet."""

from _a1_03 import bottle, tablet
from _a1_13 import STRUT, W, page
from chb.figlib import FULL, figure

H = 2.1


@figure("a1-13-one-tablet-path", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four things in a row with arrows: a jar of salt with a certificate, a bottle of thiosulfate, a bottle of iodine and a tablet. Under the arrows: 6 electrons, 1 to 6; 2 electrons, 2 to 1; 2 electrons, 1 to 1.")
def path(c):
    page(c, FULL, H)
    xs = [1.3 + k * (W - 2.6) / 3 for k in range(4)]
    bottle(c, xs[0], 1.5, 2.2, 2.6, ("salt with a", "certificate"), fill="#F3C27A", size="footnotesize")
    bottle(c, xs[1], 1.5, 2.2, 2.6, ("thiosulfate",), size="footnotesize")
    bottle(c, xs[2], 1.5, 2.2, 2.6, ("iodine",), fill="#B98A5E", size="footnotesize")
    tablet(c, xs[3], 2.45, 1.7)
    c.text((xs[3], 1.65), STRUT + "vitamin C")
    c.text((xs[3], 1.2), STRUT + "in a tablet")
    for k, (top, a, b) in enumerate((("first", "6 electrons", "1 to 6"), ("second", "2 electrons", "2 to 1"), ("third", "2 electrons", "1 to 1"))):
        x = (xs[k] + xs[k + 1]) / 2
        c.arrow((x - 0.62, 2.45), (x + 0.62, 2.45), width=1.5)
        c.text((x, 2.85), STRUT + top, color="mutedtext")
        c.text((x, 1.0), STRUT + a, size="footnotesize")
        c.text((x, 0.5), STRUT + b)
        c.segment((x, 2.3), (x, 1.3), color="light", width=0.7)

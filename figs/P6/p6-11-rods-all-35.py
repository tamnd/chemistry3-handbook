"""P6, Chapter 11, fig:rdf-rods-35. The 35 ways of three rods on ten places."""

from _p6_11 import FULL, MANY, MARK, THREE, line_with_rods, page, words

from chb.figlib import figure


@figure("p6-11-rods-all-35", size=(FULL, 3.4), kind="drawing",
        alt="Thirty-five small lines of ten places in five columns and seven rows. On each line lie three rods of two places. "
            "Fifteen lines have a filled dot at their left end, because the first two rods touch there.")
def fig(c):
    page(c, FULL, 3.4)
    order = sorted(THREE, key=lambda w: (w[1] - w[0], w))
    for n, w in enumerate(order):
        x, y = 0.55 + 2.6 * (n // 7), 7.35 - 1.05 * (n % 7)
        line_with_rods(c, x, y, 0.21, 10, w, h=0.42, thin=True)
        if w[1] - w[0] == 2:
            c.circle((x - 0.2, y + 0.21), 0.075, color=MANY, width=0.5, fill=MANY, layer=MARK)
    words(c, 0.55, 0.45, "The dot: the first two rods touch. 15 of 35 ways.", pos="right", color=MANY)

"""S13, Chapter 7, fig:roo-check-read-a-cloud. A cloud with three windows of one size: where is the electron found more often?"""

from _s13_07 import cut, field, page, speckle, spot

from chb.figlib import HALF, figure

DOTS = cut(2, 1, 0, 900, 0.44, seed=5)
WINDOW = 0.11                     # nm, the side of each window
AT = {"A": (0.0, 0.0), "B": (0.03, 0.13), "C": (-0.2, -0.27)}
COUNT = {k: sum(abs(y - u) < WINDOW / 2 and abs(z - v) < WINDOW / 2 for y, z in DOTS) for k, (u, v) in AT.items()}
assert COUNT["B"] > 2.5 * COUNT["A"] and COUNT["B"] > 3 * COUNT["C"]


@figure("s13-07-check-read-a-cloud", size=(HALF, 2.3), kind="drawing",
        alt="A cloud of blue dots in two parts, one over and one under the nucleus. Three square windows of the same size: A stands on "
            "the nucleus between the two parts, B stands in the upper part, C stands at the lower left where few dots are.")
def windows(c):
    page(c, HALF, 2.3)
    w = 2.54 * HALF
    x, y, s = w / 2, 2.92, 6.3
    field(c, x - 2.85, 0.07, 5.7, 5.7)
    speckle(c, ((x + s * a, y + s * b) for a, b in DOTS), size=1.6)
    spot(c, x, y, 0.07)
    for name, (u, v) in AT.items():
        h = s * WINDOW / 2
        p, q = x + s * u, y + s * v
        c.path([(p - h, q - h), (p + h, q - h), (p + h, q + h), (p - h, q + h)], closed=True, color="ink", width=1.4, layer=4)
        c.circle((p - h - 0.24, q), 0.19, color=None, fill="white", layer=4)
        c.text((p - h, q), rf"\textbf{{{name}}}", pos="left", gap=3)

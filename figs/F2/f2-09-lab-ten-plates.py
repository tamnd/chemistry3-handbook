"""F2, Chapter 9, fig:tlc-lab-ten-plates. Ten plates of one flask, in a wrong order."""

import math

from _f2_09_labs import EYE, HEIGHT, plates
from _f2_09_plate import page, plate

from chb.figlib import FULL, figure

W, WAY, S, M = 28, 52, 8.5, 19.5


def dark(amount):
    """How dark a spot is drawn. Below the limit of the eye it is not drawn at all."""
    return 0 if amount < EYE else 0.24 + 0.76 * (1 - math.exp(-(amount - EYE) / 3))


@figure("f2-09-lab-ten-plates", size=(FULL, 3.55), kind="apparatus",
        alt="Ten small plates in two rows, with the letters A to J. Each has a lane S with one spot and a lane M with one, two or three spots at three heights. How dark each spot is differs from plate to plate.")
def ten_plates(c):
    page(c, FULL, 3.55)
    k = 0.05
    for i, (letter, (_, _, amounts, factor)) in enumerate(sorted(plates().items())):
        x, y = 0.55 + 2.65 * (i % 5), 4.95 - 4.4 * (i // 5)
        spots = [(S, WAY * HEIGHT["S"] * factor, dark(10), 2.7)]
        spots += [(M, WAY * HEIGHT[n] * factor, dark(a), 2.7) for n, a in amounts.items() if a >= EYE]
        p = plate(c, (x, y), k, w=W, h=70, lanes=(S, M), names=("S", "M"), spots=spots)
        c.text((p(W, 0)[0] + 0.14, p(0, 50)[1]), letter, pos="right", gap=0)

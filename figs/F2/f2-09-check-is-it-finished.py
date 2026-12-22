"""F2, Chapter 9, fig:tlc-check-is-it-finished. Check question: four plates of four flasks."""

from _f2_09_course import HIGH, LOW
from _f2_09_plate import page, plate

from chb.figlib import FULL, figure

S, B = (8, HIGH, 1.0), (20, HIGH, 1.0)
PLATES = (("1", [(20, LOW, 0.7), (32, HIGH, 0.5), (32, LOW, 0.7)]), ("2", [(32, HIGH, 1.0)]), ("3", [(20, LOW, 0.9), (32, LOW, 0.9), (20, 4, 0.7), (32, 4, 0.7)]), ("4", [(20, LOW, 1.0), (32, LOW, 1.0)]))


@figure("f2-09-check-is-it-finished", size=(FULL, 2.45), kind="apparatus",
        alt="Four plates with the lanes S, B and M. On plate 1 lane M has a spot at the height of S and a lower one. On plate 2 lane M has only the spot at the height of S. On plate 3 lane M has a lower spot and one near the start line. On plate 4 lane M has only the lower spot.")
def check(c):
    page(c, FULL, 2.45)
    k = 0.068
    for i, (name, spots) in enumerate(PLATES):
        x = 0.35 + 3.35 * i
        plate(c, (x, 0.8), k, w=40, lanes=(8, 20, 32), names=("S", "B", "M"), spots=[S, B, *spots])
        c.text((x + 20 * k, 0.38), f"plate {name}", gap=0)

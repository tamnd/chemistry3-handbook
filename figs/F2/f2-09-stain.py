"""F2, Chapter 9, fig:tlc-stain. One plate under the lamp and after a stain, as an idea."""

from _f2_09 import RED, spot
from _f2_09_plate import page, plate

from chb.figlib import WIDE, figure


@figure("f2-09-stain", size=(WIDE, 2.45), kind="apparatus",
        alt="The same plate twice, with lanes 1 to 3. Under the lamp lanes 1 and 3 have a dark spot and lane 2 is empty. After a stain lanes 2 and 3 have a coloured spot at other heights and lane 1 is empty.")
def stain(c):
    page(c, WIDE, 2.45)
    k = 0.066
    a = {"lanes": (8, 18, 28), "names": ("1", "2", "3"), "w": 36}
    plate(c, (1.6, 0.8), k, spots=[(8, 35), (28, 35)], **a)
    p = plate(c, (6.8, 0.8), k, lamp=False, **a)
    for x in (18, 28):
        spot(c, p(x, 14), RED, 0.21, 0.18)
    c.arrow((4.6, 3.2), (6.2, 3.2), width=1.6)
    c.text((1.6 + 18 * k, 0.35), "(a) under the lamp", gap=0)
    c.text((6.8 + 18 * k, 0.35), "(b) after a stain", gap=0)

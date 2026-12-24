"""I2, Chapter 4, fig:cfs-check-d2. Two electrons, laid in three ways."""

from _i2 import AIMS, BETWEEN
from _i2_04 import page

from chb.figlib import FULL, boxes, figure

WAYS = (("P", ("u", "u", ""), ("", "")), ("Q", ("u", "", ""), ("u", "")), ("R", ("", "", ""), ("u", "u")))


@figure("i2-04-check-energy-of-d2", size=(FULL, 1.95), aspect="auto", kind="energy-profile",
        alt="Three pairs of shelves with two electrons each. P has both on the lower shelf in two orbitals. Q has one below and one above. R has both on the upper shelf.")
def check_energy_of_d2(c):
    page(c, FULL, 1.95)
    for k, (name, low, high) in enumerate(WAYS):
        x = 2.4 + 4.3 * k
        c.text((x, 0.4), rf"\strut {name}", gap=0)
        for y, row, hue in ((1.2, low, BETWEEN), (3.3, high, AIMS)):
            for i, arrows in enumerate(row):
                a = x + (i - (len(row) - 1) / 2) * 0.76 - 0.31
                c.segment((a, y), (a + 0.62, y), color=hue, width=2.2)
                if arrows:
                    boxes.spin(c, a + 0.31, y + 0.26, arrows, height=0.62)

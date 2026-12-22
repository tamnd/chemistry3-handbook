"""F2, Chapter 13, fig:was-hundred. A litre and a hundred litres as cubes, on one scale with a person."""

from _f2_01 import person
from _f2_13 import BLUE, WATER, tint, words

from chb.figlib import FULL, figure

U = 4.4 / 170                                # drawing units for a centimetre


def cube(c, x, y, edge, k):
    a, d = edge * U, 0.42 * edge * U
    for pts, more in (([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], 0), ([(x, y + a), (x + a, y + a), (x + a + d, y + a + 0.6 * d), (x + d, y + a + 0.6 * d)], 0.04),
                      ([(x + a, y), (x + a + d, y + 0.6 * d), (x + a + d, y + a + 0.6 * d), (x + a, y + a)], -0.12)):
        c.polygon(pts, fill=tint(BLUE, min(0.97, k + more)), color=BLUE, width=0.8)


@figure("f2-13-one-to-hundred-litres", size=(0.8 * FULL, 2.3), kind="drawing",
        alt="A person of 170 centimetres. On the floor stand a cube of one litre with an edge of 10 centimetres, dark blue, and a cube of 100 litres with an edge of 46 centimetres, very "
            "pale. The small one has pH 1, the large one pH 3, and both have 0.10 mole of acid.")
def hundred(c):
    c.view(0, 10.72, 0, 6.16)
    c.segment((0.1, 1.35), (10.6, 1.35), width=0.9)
    person(c, 1.6, 1.35, 4.4, arms=[[(0.12, 0.7), (0.17, 0.55), (0.13, 0.42)], [(-0.12, 0.7), (-0.17, 0.55), (-0.13, 0.42)]])
    cube(c, 4.2, 1.35, 10, 0.3)
    cube(c, 7.2, 1.35, 46.4, 0.86)
    words(c, 4.4, 1.0, ["1 L, pH 1", "0.10 mol"], step=0.42)
    words(c, 7.95, 1.0, ["100 L, pH 3", "0.10 mol"], step=0.42)
    c.arrow((5.0, 1.75), (6.95, 1.75), color=WATER, width=1.2)
    words(c, 5.95, 2.1, "99 L of water", color=WATER)

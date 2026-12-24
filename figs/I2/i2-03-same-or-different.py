"""I2, Chapter 3, fig:cis-same-or-different. Three drawings of an octahedron with four A and two B."""

from _i2_03 import number, octahedron, page, panel

from chb.figlib import FULL, figure

PLACES = ((0, 2), (2, 3), (0, 1))


@figure("i2-03-same-or-different", size=(FULL, 1.75), aspect="auto", kind="molecule-3d",
        alt="Three drawings of an octahedron with a metal M. In the first one the two B are above and in front on the left. In the second one both B are in "
            "front, left and right. In the third one they are above and below. All other places have an A.")
def same_or_different(c):
    page(c, FULL, 1.75)
    for k, places in enumerate(PLACES):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.12, 0.1, x + 2.12, 4.35)
        octahedron(c, x, 2.2, "M", ["B" if i in places else "A" for i in range(6)], s=1.35, r=0.34)
        number(c, (x - 1.75, 3.98), k + 1)

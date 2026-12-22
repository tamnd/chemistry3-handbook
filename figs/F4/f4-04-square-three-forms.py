"""F4, Chapter 4, fig:cpx-four-different. Four different ligands on a square: three forms."""

from _f4_complex import page, square
from _f4_tags import MARK, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-square-three-forms", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="Three squares with a metal M in the middle and A at the upper left. In the first B is across from A, in the second C, "
            "and in the third D. The other two letters fill the corners that are left.")
def square_three_forms(c):
    page(c, FULL, 1.7)
    for x, four in ((2.3, "ACBD"), (6.73, "ABCD"), (11.15, "ABDC")):
        y = 2.4
        c.segment((x - 0.78 * 1.35, y + 0.78 * 1.35), (x + 0.78 * 1.35, y - 0.78 * 1.35), color=MARK, width=5.0, opacity=0.25)
        square(c, x, y, "M", four, s=1.35, r=0.38, m=0.34)
        c.text((x, 0.35), STRUT + f"across from A: {four[2]}", color=MARK)

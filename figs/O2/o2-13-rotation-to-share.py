"""O2, Chapter 13, fig:sug-rotation-to-share. A ruler from β-glucose at +18.7 to α-glucose at +112.2, with the end of the dial at +52.7."""

from _o2_13 import ALPHA, BETA, page, ruler, say

from chb.figlib import FULL, figure

H = 1.45


@figure("o2-13-rotation-to-share", size=(FULL, H), aspect="auto", kind="graph",
        alt="A ruler. Its left end is pure β-glucose at +18.7 and its right end is pure α-glucose at +112.2. A green mark stands at +52.7. From the left end to the mark it is 34.0, and the whole ruler is 93.5 long.")
def share(c):
    page(c, FULL, H)
    at = ruler(c, 1.5, 11.9, 1.75, 18.7, 112.2, 52.7, "")
    say(c, (at(18.7) + at(52.7)) / 2, 0.55, "34.0 from β", BETA)
    say(c, (at(52.7) + at(112.2)) / 2, 0.55, "59.5 still to go", ALPHA)

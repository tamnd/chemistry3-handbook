"""M1, Chapter 1, fig:btl-the-two-ends. A chain of PET with a hydrogen atom at one end and an OH group at the other."""

from _m1_01 import ONE, PET, TWO, Strip, page, words

from chb.figlib import FULL, figure


@figure("m1-01-the-two-ends", size=(FULL, 1.75), kind="structure",
        alt="The repeat unit of PET between brackets with the number 104. At the open bond on the left stands H, and at the open bond on the right stands OH, both in colour.")
def ends(c):
    page(c, FULL, 1.75)
    s = Strip(c, PET, 6.6, 2.6, bond=0.95, turn="level", centre=True)
    s.bracket(0, 7, "104", pad=0.25)
    a, b = s.ends
    words(c, a[0] - 0.22, a[1], "H", ONE)
    words(c, b[0] + 0.1, b[1], "OH", TWO, pos="right")
    words(c, a[0] - 0.22, a[1] - 0.95, "once", ONE)
    words(c, b[0] + 0.35, a[1] - 0.95, "once", TWO)
    words(c, 6.6, 0.3, "104 times")

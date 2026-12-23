"""O1, Chapter 10, fig:alk-cloud. The cloud of ethene, computed from two 2p orbitals, from the side and along the bond."""

from _o1_10 import GREY, RICH, clouded, mol, page, words

from chb.figlib import FULL, figure

H = 2.15


@figure("o1-10-cloud-above-below", size=(FULL, H), kind="orbital",
        alt="Left: a molecule of ethene that lies flat in a grey sheet, seen from the side. One long red cloud lies above the two carbon "
            "atoms and one below them. Right: the same molecule seen along the bond between the carbon atoms: one red drop above the sheet "
            "and one below it.")
def cloud(c):
    page(c, FULL, H)
    m = mol("ethene")
    clouded(c, m, 1, 2, 12, 14, 1.25, (3.7, 3.0), sheet=2.3)
    clouded(c, m, 1, 2, 84, 10, 1.25, (10.3, 3.0), sheet=1.9)
    c.path([(6.45, 4.75), (4.75, 4.25)], color=RICH, width=0.6, arrow="->")
    words(c, 7.0, 5.0, "one pair, two halves", RICH)
    c.path([(6.45, 1.0), (4.75, 1.75)], color=RICH, width=0.6, arrow="->")
    words(c, 7.0, 0.75, "rich in electrons", RICH)
    words(c, 3.7, 0.3, "from the side", GREY)
    words(c, 10.3, 0.3, "along the bond", GREY)

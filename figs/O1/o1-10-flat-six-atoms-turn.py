"""O1, Chapter 10, fig:alk-flat-six. Ethene and propene with their clouds from above and from the side: the still picture of the moving
figure."""

import numpy as np

from _o1_10 import GREY, clouded, flat, mol, page, words

from chb.figlib import FULL, figure

H = 3.0


@figure("o1-10-flat-six-atoms-turn", size=(FULL, H), kind="molecule-3d",
        alt="Four pictures. Above, ethene and propene seen from above: the cloud covers the two carbon atoms of the double bond, and the group "
            "CH3 of propene stands beside it. Below, both from the side: six atoms lie on one line, one half of the cloud is above and one "
            "below, and two hydrogen atoms of the group CH3 stand out of the line.")
def flat_six(c):
    page(c, FULL, H)
    e, p = mol("ethene"), mol("propene")
    sheet = np.abs(flat(p, 2, 3)[[0, 1, 2, 6, 7, 8], 1]).max()
    assert sheet < 0.01
    for x, m, a, b, name in ((4.4, e, 1, 2, "ethene"), (10.2, p, 3, 2, "propene")):
        clouded(c, m, a, b, 0, 78, 1.0, (x, 5.2), opacity=0.4)
        clouded(c, m, a, b, 0, 4, 1.0, (x, 2.0), sheet=2.2)
        words(c, x, 7.2, name)
    words(c, 0.1, 5.2, "from above", GREY, "right")
    words(c, 0.1, 2.0, "from the side", GREY, "right")

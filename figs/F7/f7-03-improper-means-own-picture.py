"""F7, Chapter 3, fig:fbd-own-picture. The argument with the sheet that has four flaps: S4, and the same with the mirror on the other side."""

import numpy as np
from _f7 import IMPROPER, MIRROR, TURN
from _f7_03 import FLAT, flaps, lost, page, sheet, spin

from chb.figlib import FULL, figure


@figure("f7-03-improper-means-own-picture", size=(FULL, 3.5), kind="drawing",
        alt="Two rows. Upper row: the sheet with four flaps, a blue arrow to the sheet after a quarter turn, an orange arrow to the sheet after the mirror as well, which looks like the first one, with an equals sign. Lower row: the turned sheet on the left and the mirror picture of the first sheet on the right look the same, with an equals sign between them. A red dot marks one flap in the upper row.")
def steps(c):
    page(c, FULL, 3.5)
    quarter = spin(90)
    assert not lost(FLAT @ quarter) and lost(quarter) and lost(FLAT)
    a = sorted(tuple(np.round((p @ quarter.T).mean(axis=0), 6) + 0.0) for p, _, _ in flaps())
    b = sorted(tuple(np.round((p @ FLAT.T).mean(axis=0), 6) + 0.0) for p, _, _ in flaps())
    assert a == b                                                               # the turned sheet is the mirror picture
    way = (27, 27, 0.92)
    for x, move, words in ((1.9, np.eye(3), "the sheet"), (6.7, quarter, "a quarter turn"), (11.5, FLAT @ quarter, "and then the mirror")):
        sheet(c, (*way, (x, 7.0)), move=move, dot=0)
        c.text((x, 5.35), words, size="small")
    c.arrow((3.75, 7.0), (4.85, 7.0), color=TURN, width=1.8)
    c.arrow((8.55, 7.0), (9.65, 7.0), color=MIRROR, width=1.8)
    c.text((6.7, 4.72), "The last one covers the first one.", size="small", color=IMPROPER)
    c.segment((0.5, 4.2), (12.9, 4.2), color="light", width=0.8)
    for x, move, words in ((3.4, quarter, "the turned sheet"), (10.0, FLAT, "the mirror picture of the sheet")):
        sheet(c, (*way, (x, 2.5)), move=move)
        c.text((x, 0.75), words, size="small")
    c.label((6.7, 2.5), "=", pos="center", size="large")

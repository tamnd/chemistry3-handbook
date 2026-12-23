"""O1, Chapter 12, fig:rad-check-stop. A check question: which of the four can stop a chain?"""

from _o1_12 import page, put, skeletal, words

from chb.figlib import FULL, figure

H = 2.3


@figure("o1-12-check-stop-the-chain", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four molecules. BHT, a benzene ring with an O-H group and two large groups beside it. Decane, a chain of ten carbons. Ascorbic acid, a "
            "small ring with an O-H group on each end of a double bond. Menthol, a ring without double bonds with one O-H group.")
def check_stop(c):
    page(c, FULL, H)
    names = [("bht", "BHT", 0.53), ("decane", "decane", 0.4), ("ascorbic-acid", "ascorbic acid", 0.53), ("menthol", "menthol", 0.53)]
    boxes = [skeletal(c.__class__(), name, bond=bond).box for name, _, bond in names]
    gap = (13.46 - 0.3 - sum(b[2] - b[0] for b in boxes)) / 3
    x = 0.15
    for (name, t, bond), b in zip(names, boxes, strict=True):
        put(c, lambda cc, p: skeletal(cc, name, p, bond=bond), x, 3.35)
        words(c, x + (b[2] - b[0]) / 2, 0.5, t)
        x += b[2] - b[0] + gap
    assert gap > 0.3, gap

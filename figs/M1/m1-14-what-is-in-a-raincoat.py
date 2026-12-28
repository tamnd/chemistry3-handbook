"""M1, Chapter 14: the chain and three helpers in a soft plastic."""

from _m1_14 import ONE, RADICAL, THREE, TWO, bar, page, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-what-is-in-a-raincoat", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Table with bars. Chain of PVC: long bar, holds the sleeve together. Plasticizer: a bar of about half that length, makes it "
             "bend, without it the sleeve gets stiff and cracks. Stabilizer: a thin bar, stops radicals and acid, without it the chains are "
             "cut. Colour: a thin bar, gives the colour, without it the sleeve is pale.")
def raincoat(c):
    page(c, FULL, H)
    rows = (("chain, PVC", 60, ONE, "holds it together", "nothing is left"), ("plasticizer", 35, TWO, "lets the chains slide", "stiff, and it cracks"),
            ("stabilizer", 2, THREE, "takes the attackers", "the chains are cut"), ("colour", 1, RADICAL, "takes up light", "it is pale"))
    for x, t in ((0.2, "in the sleeve"), (3.0, "share"), (6.7, "what it does"), (10.3, "when it is gone")):
        words(c, x, 5.75, t, "mutedtext", "right")
    c.segment((0.2, 5.4), (13.2, 5.4), color="ink", width=0.9)
    for k, (name, share, ink, does, gone) in enumerate(rows):
        y = 4.65 - 1.2 * k
        words(c, 0.2, y, name, "ink", "right")
        bar(c, 3.0, y - 0.25, 3.0 + 0.055 * share, y + 0.25, ink)
        words(c, 6.7, y, does, "ink", "right")
        words(c, 10.3, y, gone, "ink", "right")
        c.segment((0.2, y - 0.6), (13.2, y - 0.6), color="light" if k < 3 else "ink", width=0.7)

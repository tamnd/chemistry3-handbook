"""O1, Chapter 11, fig:cjg-water. Water adds to propyne, and the enol becomes the ketone."""

from _o1_11 import centred, page, state, step, way, words

from chb.figlib import FULL, figure

H = 3.0


@figure("o1-11-water-gives-a-ketone", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Upper row: propyne and water give prop-1-en-2-ol, an enol. Lower row: the pi bond of the enol takes a proton from the oxonium "
            "ion at the end carbon; then water takes the proton of the OH group and the pair of the O-H bond closes the C=O bond of propanone.")
def water(c):
    page(c, FULL, H)
    centred(c, "propyne", 2.4, 6.45)
    words(c, 2.4, 5.8, "propyne", "mutedtext")
    way(c, 4.4, 6.45, 2.4, "water and a catalyst")
    centred(c, "prop-1-en-2-ol", 8.4, 6.3)
    words(c, 8.4, 5.05, "prop-1-en-2-ol, an enol", "mutedtext")
    m = step("propenol-becomes-propanone")
    y, x = 2.45, 0.3
    for k, text in enumerate(("a proton comes", "a proton goes", "propanone"), 1):
        d, _ = state(c, m, k, x, y, bond=0.7)
        words(c, (d.box[0] + d.box[2]) / 2, 0.45, text, "mutedtext")
        if k < 3:
            x = way(c, d.box[2] + 0.12, y, 0.5) + 0.12

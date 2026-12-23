"""O1, Chapter 11, fig:cjg-retinal. Beta-carotene, and retinal, which is about half of it."""

from _o1_11 import SECOND, centred, page, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o1-11-half-of-it-in-the-eye", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, the skeleton of beta-carotene with a dashed line through the double bond in its middle. Below, retinal: one ring, half of the chain, and an "
            "oxygen atom at the end where the chain was cut.")
def half(c):
    page(c, FULL, H)
    d = centred(c, "beta-carotene", 6.73, 5.0, bond=0.56)
    x0, y0, x1, y1 = d.box
    x, y = (x0 + x1) / 2, (y0 + y1) / 2
    c.segment((x, y + 0.75), (x, y - 0.75), color=SECOND, width=1.0, dash="dashed")
    words(c, 0.2, 6.2, "β-carotene, 40 carbon atoms, 11 double bonds in a row", "mutedtext", "right")
    centred(c, "retinal", 6.73, 1.9, bond=0.56)
    words(c, 0.2, 0.45, "retinal, 20 carbon atoms, 5 double bonds of carbon and one of oxygen", "mutedtext", "right")

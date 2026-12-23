"""P4, Chapter 9, fig:alo-summary. The chapter on one page."""

from _p4_09 import COOL, FORMED, FULL, HOT, INK, M, SMALL, blob, boxed, card, clock, halves, page, partner, text, tint

from chb.figlib import figure

H = 3.3


@figure("p4-09-summary-alone", size=(FULL, H), kind="drawing",
        alt="Three boxes in a row with arrows to the right. Box 1, a partner gives: a cool molecule and M. Box 2, the molecule keeps: a hot molecule with a clock. Box 3, two ways: the bond gets the energy and it opens, or the next "
            "partner gets it and it is cool again. Below, a long arrow to the left: two that join, and a partner that takes.")
def summary(c):
    page(c, FULL, H)
    y0, y1, y = 2.55, 8.05, 5.4
    for x, w, words, col in ((0.3, 3.7, "A partner gives.", M), (4.85, 3.5, "The molecule keeps.", HOT), (9.2, 3.9, "Who gets it?", INK)):
        card(c, x, y0, x + w, y1, color=col, fill=tint(col, 0.96))
        text(c, x + w / 2, y1 - 0.42, words, col)
    partner(c, 0.95, y + 0.75, 0.26, go=(0.7, -0.3), width=2.0)
    blob(c, 2.75, y + 0.15, 0.27)
    text(c, 2.15, 3.95, "thin gas: rare gifts,", INK, size=SMALL)
    text(c, 2.15, 3.45, "order two", INK, size=SMALL)
    blob(c, 5.85, y + 0.3, 0.3, hot=True)
    clock(c, 7.4, y + 0.35, 0.5, 0.35)
    text(c, 6.6, 3.95, "many springs:", INK, size=SMALL)
    text(c, 6.6, 3.45, "a long wait", INK, size=SMALL)
    for a, b in ((4.05, 4.8), (8.4, 9.15)):
        c.arrow((a, y + 0.2), (b, y + 0.2), color=INK, width=1.6)
    halves(c, 10.35, 6.6, 0.22, 0.45, 0)
    text(c, 11.5, 6.6, "the bond", FORMED, "right", gap=0, size=SMALL)
    c.segment((9.45, 5.85), (12.85, 5.85), color="muted", width=0.6, dash="dashed")
    blob(c, 9.85, 5.15, 0.23)
    partner(c, 10.65, 5.0, 0.2, go=(0.42, 0.2), width=1.8)
    text(c, 11.5, 5.0, "the next", COOL, "right", gap=0, size=SMALL)
    text(c, 11.5, 4.55, "partner", COOL, "right", gap=0, size=SMALL)
    text(c, 11.15, 3.75, "dense gas: nearly all", INK, size=SMALL)
    text(c, 11.15, 3.25, "are cooled, order one", INK, size=SMALL)
    c.arrow((13.0, 1.85), (0.4, 1.85), color=FORMED, width=1.8)
    boxed(c, 0.3, 0.3, 13.1, 1.4, "Backwards: two meet, a third one takes the energy, and the two stay.", color=FORMED)

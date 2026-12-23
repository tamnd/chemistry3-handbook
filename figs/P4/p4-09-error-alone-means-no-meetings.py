"""P4, Chapter 9, fig:alo-error-no-meetings. Two pictures of a gas with order one: the wrong idea and what goes on."""

from _p4_09 import FORMED, FULL, HOT, INK, SMALL, blob, card, clock, page, partner, text, tint

from chb.figlib import figure

H = 2.75


@figure("p4-09-error-alone-means-no-meetings", size=(FULL, H), kind="drawing",
        alt="Two boxes. Left, crossed out: three molecules sit far apart, each with a clock of its own, and nobody hits anybody. Right: molecules and many partners M fly about and hit each other, one molecule is hot and one has "
            "opened.")
def error(c):
    page(c, FULL, H)
    card(c, 0.3, 0.3, 6.5, 6.7, color=HOT, fill=tint(HOT, 0.97))
    card(c, 6.9, 0.3, 13.1, 6.7, color=FORMED, fill=tint(FORMED, 0.97))
    text(c, 3.4, 6.3, "the wrong idea", HOT)
    text(c, 10.0, 6.3, "what goes on", FORMED)
    for x, y, part in ((1.6, 4.9, 0.2), (4.6, 4.6, 0.55), (2.7, 2.7, 0.8)):
        blob(c, x - 0.1, y, 0.24)
        clock(c, x + 0.95, y + 0.1, 0.4, part)
    text(c, 3.4, 1.35, "Each waits for itself.", INK, size=SMALL)
    text(c, 3.4, 0.85, "Nobody else is needed.", INK, size=SMALL)
    c.segment((0.75, 1.8), (6.05, 5.75), color=HOT, width=1.3)
    c.segment((0.75, 5.75), (6.05, 1.8), color=HOT, width=1.3)
    for x, y, go in ((7.5, 5.4, (0.5, -0.3)), (9.35, 5.55, (0.1, -0.5)), (10.7, 5.0, (0.5, 0.25)), (12.6, 5.3, (-0.45, -0.3)), (7.5, 3.3, (0.35, 0.4)), (9.6, 3.45, (0.55, 0.1)),
                     (12.6, 3.2, (-0.4, 0.35)), (7.6, 2.15, (0.6, 0.1)), (10.5, 2.3, (-0.5, 0.1)), (12.55, 2.15, (-0.1, 0.4))):
        partner(c, x, y, 0.19, "", go=go, width=0.9)
    blob(c, 8.5, 4.55, 0.24)
    blob(c, 11.55, 4.35, 0.24, turn=-30)
    blob(c, 9.05, 2.55, 0.24, turn=70)
    blob(c, 11.45, 2.95, 0.21, hot=True, turn=40)
    text(c, 10.0, 1.35, "Billions of hits for each opening:", INK, size=SMALL)
    text(c, 10.0, 0.85, "they give energy and take it back.", INK, size=SMALL)

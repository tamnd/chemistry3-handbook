"""B2, Chapter 12: the trays between the photosystems, before the light and a minute later."""

from _b2_12 import GREY, LEAF, RED, WRONG, arrow, cross, lines, page, panel, photon, tray, words

from chb.figlib import FULL, figure

H = 2.4


@figure("b2-12-answer-one-light", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two pictures. Before the light the six trays between the two photosystems are empty. A minute later all six are full, a cross stands on the way to photosystem I, "
            "and a second cross on the way out of photosystem II.")
def one(c):
    page(c, FULL, H)
    for k, (x0, t) in enumerate(((0.1, "before the light"), (6.8, "a minute later"))):
        panel(c, x0, 0.1, x0 + 6.55, 6.0, GREY, 0.97)
        words(c, x0 + 3.28, 5.6, t)
        for x, n, on in ((0.95, "II", True), (5.6, "I", False)):
            c.rounded_rect(x0 + x - 0.55, 2.3, x0 + x + 0.55, 3.7, 0.12, fill="#D9E4C4" if on else "#ECEDEF", color=LEAF if on else GREY, width=1.2)
            words(c, x0 + x, 3.0, n)
        for i in range(6):
            tray(c, x0 + 2.55 + 0.72 * (i % 3), 3.4 - 0.8 * (i // 3), k == 1, True, 0.26, "")
        arrow(c, (x0 + 1.55, 3.0), (x0 + 2.15, 3.0), "mutedtext", 1.4)
        arrow(c, (x0 + 4.4, 3.0), (x0 + 5.0, 3.0), "mutedtext", 1.4)
        if k:
            cross(c, x0 + 1.85, 3.0, 0.2, WRONG)
            cross(c, x0 + 4.7, 3.0, 0.2, WRONG)
            photon(c, (x0 + 0.25, 5.1), (x0 + 0.85, 3.8), RED, 3, 0.08)
        lines(c, x0 + 3.28, 1.2, ["six empty trays"] if not k else ["six full trays:", "nobody takes, nobody gives"], "mutedtext")

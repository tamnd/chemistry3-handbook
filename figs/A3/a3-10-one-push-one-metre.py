"""A3, Chapter 10: one push one metre."""

from _a3_10 import ANALYTE, HEAVY, LIGHT, METAL, PART, WRONG, ion, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-one-push-one-metre", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="The same tube three times. At the start a crowd of small, middle and large ions stands behind the push. On the way the "
            "small ones are ahead. At the end the small ones touch the detector, the middle ones follow and the large ones are the "
            "last.")
def one_push_one_metre(c):
    page(c, FULL, 2.7)
    for k, t in enumerate(("start", "on the way", "end")):
        y = 5.35 - 1.95 * k
        c.rounded_rect(1.9, y - 0.75, 12.6, y + 0.75, 0.12, color=METAL, width=1.0)
        words(c, 0.15, y, t, pos="right")
        c.segment((2.2, y - 0.6), (2.2, y + 0.6), color=WRONG, width=2.0)
        c.segment((3.0, y - 0.6), (3.0, y + 0.6), color=WRONG, width=1.2, dash="dotted")
        c.polygon([(12.3, y - 0.6), (12.55, y - 0.6), (12.55, y + 0.6), (12.3, y + 0.6)], fill=tint(PART["detector"], 0.4), color=PART["detector"], width=0.9)
        for j, r, v, ink in ((1, 0.13, 1.0, LIGHT), (0, 0.18, 0.77, ANALYTE), (-1, 0.24, 0.62, HEAVY)):
            x = (2.6, 3.0 + 4.6 * v, 3.0 + 9.15 * v)[k]
            ion(c, x, y + 0.45 * j, r if k else 0.75 * r, ink)
            if k:
                ion(c, x - 0.6, y + 0.45 * j, r, ink)
            if k == 1:
                c.arrow((x + 0.4, y + 0.45 * j), (x + 0.4 + 1.6 * v, y + 0.45 * j), color=ink, width=1.3)
    words(c, 2.6, 0.3, "push", WRONG)
    words(c, 7.5, 0.3, "one metre without a force", "mutedtext")
    words(c, 12.3, 0.3, "detector", PART["detector"])

"""B2, Chapter 9: drop of blood on paper."""

from _b2_09 import GREY, INK, METAL, NITROGEN, WRONG, level, page, step, tint, words
from chb.figlib import FULL, figure, molecules


@figure("b2-09-drop-of-blood-on-paper", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="On the left a card of filter paper with four dried round drops. An arrow leads to a row of seven bars for the levels "
            "of seven molecules. One bar is many times higher than its short dashed line, and the others are near theirs.")
def drop_of_blood_on_paper(c):
    page(c, FULL, 2.3)
    c.rounded_rect(0.4, 1.0, 5.2, 4.9, 0.12, color=METAL, width=1.0, fill="#FBF7EC")
    words(c, 2.8, 5.3, "a card of filter paper", GREY)
    for i, w in enumerate((3.1, 2.3)):
        c.segment((0.75, 4.4 - 0.45 * i), (0.75 + w, 4.4 - 0.45 * i), color="#C5CAD1", width=2.6)
    for i in range(4):
        x = 1.15 + 1.1 * i
        c.circle((x, 2.2), 0.46, fill=None, color=METAL, width=0.8, dash="dotted")
        c.circle((x, 2.2), 0.37, fill="#9F3A32", color="#7F1D1D", width=0.7)
    c.arrow((5.5, 2.9), (6.6, 2.9), color=INK, width=1.6)
    words(c, 10.0, 5.3, "the levels of some small molecules, invented", GREY)
    c.segment((7.0, 1.0), (13.1, 1.0), color=INK, width=1.0)
    for i, (s, u) in enumerate(((1.0, 1.05), (0.72, 0.65), (1.2, 1.15), (3.6, 0.62), (0.55, 0.6), (0.92, 0.85), (0.7, 0.74))):
        x = 7.25 + 0.82 * i
        ink = WRONG if s > 2 else NITROGEN
        c.polygon([(x, 1.0), (x + 0.5, 1.0), (x + 0.5, 1.0 + s), (x, 1.0 + s)], fill=tint(ink, 0.6), color=ink, width=1.0)
        c.segment((x - 0.1, 1.0 + u), (x + 0.6, 1.0 + u), color=GREY, width=1.1, dash="dashed", layer=3)
    words(c, 10.25, 4.2, "one crowd: which step", WRONG, "right")
    words(c, 10.25, 3.78, "is behind it?", WRONG, "right")
    words(c, 10.0, 0.5, "dashed: the healthy level")

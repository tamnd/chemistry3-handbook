"""B3, Chapter 7, fig:rnp-strip-lab. The strip of the paper lab: flat, with the introns folded up, and with both folds cut off."""

from _b3 import EDGE, page, tint
from _b3_01 import lines, scissors, words
from _b3_07 import BRANCH, INKS, INTRON, box, strip
from chb.figlib import FULL, figure


@figure("b3-07-strip-lab", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="Three states of a paper strip. Flat, with five pieces and a length of 143.1 cm. Then with the two introns folded into loops that stand up between the three exons. Then without the loops, taped at two seams, with a length of 46.5 cm.")
def strip_lab(c):
    page(c, FULL, 2.85)
    s = 12.6 / 1431
    strip(c, 0.4, 6.0, 12.6, 0.42, text=False)
    words(c, 0.4, 6.65, "1. flat: 143.1 cm", "right")
    words(c, 0.4, 5.2, "2. fold", "right")
    x, y = 4.6, 3.1
    w = {k: v * s * 1.4 for k, v in (("exon 1", 42), ("exon 2", 204), ("exon 3", 219))}
    u = x
    for k, name in enumerate(w):
        box(c, u, y - 0.12, u + w[name], y + 0.12, tint(INKS[name], 0.6), INKS[name])
        u += w[name] + 0.12
        if k < 2:
            h = (0.75, 1.85)[k]
            c.path([(u - 0.09, y), (u - 0.09, y + h), (u - 0.03, y + h), (u - 0.03, y)], color=INTRON, width=2.4)
            scissors(c, u - 0.06, y - 0.18, 0.4, 90, BRANCH)
    lines(c, 9.4, 3.9, ("a loop is an intron,", "folded in its middle"), "right", "mutedtext")
    words(c, 0.4, 1.75, "3. cut and tape: 46.5 cm", "right")
    p = strip(c, 0.4, 0.8, 0, 0.42, scale=s, text=False, drop=("intron 1", "intron 2"))
    for name in ("exon 2", "exon 3"):
        box(c, p[name][0] - 0.13, 0.5, p[name][0] + 0.13, 1.1, "#FEF9C3", EDGE, 0.7)

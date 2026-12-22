"""F4, Chapter 4, fig:cpx-old-chloro. The purple salt with its older and with its newer name."""

from _f4_cobalt import FORMULA, SALTS
from _f4_tags import COUNT, MARK, STRUT, page, tag

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-old-chloro", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="Two labels for one purple salt. The older label says pentaamminechlorocobalt(III) chloride. The newer label says "
            "pentaamminechloridocobalt(III) chloride. Only chloro and chlorido differ.")
def old_chloro(c):
    page(c, FULL, 1.45)
    purple = SALTS[1][2]
    for k, (when, piece, w, colour) in enumerate((("an older label", "chloro", 1.12, COUNT), ("a newer label", "chlorido", 1.4, MARK))):
        x = 0.1 + 6.8 * k
        c.rounded_rect(x, 0.1, x + 6.45, 3.58, 0.12, fill="#FFFDF5", width=0.9)
        c.rounded_rect(x + 0.2, 2.32, x + 1.5, 3.4, 0.1, fill=purple, color=purple)
        c.text((x + 1.8, 3.13), STRUT + when, pos="right", gap=0, color="muted")
        c.label((x + 1.8, 2.57), FORMULA[1], pos="right", gap=0)
        u = x + 0.2
        for words, wide, hue in (("pentaammine", 2.05, None), (piece, w, colour), ("cobalt(III)", 1.65, None)):
            u = tag(c, u, 1.3, words, wide, hue)
        c.text((x + 0.25, 0.55), STRUT + "chloride", pos="right", gap=0)

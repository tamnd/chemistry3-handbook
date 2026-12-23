"""O1, Chapter 9, fig:eli-check-map. Three flasks as points on the map of shares, for the check questions."""

from _o1_09 import CENTRE, IN, page, put_sk, tint, words
from _o1_09_map import BROMIDES

from chb.figlib import FULL, figure

FLASKS = (("A", "bromomethane", 2, r"\emph{tert}-butoxide"), ("B", "2-bromo-2-methylpropane", 2, "ethoxide"), ("C", "2-bromopropane", 0, "methanethiolate"))


@figure("o1-09-check-use-the-map", size=(FULL, 2.6), kind="phase-map",
        alt="A small empty map with five rows of bromides and three columns of partners. Point A: bromomethane and a strong base, tert-butoxide. Point B: 2-bromo-2-methylpropane and a strong base, "
            "ethoxide. Point C: 2-bromopropane and a good nucleophile that is a weak base, methanethiolate.")
def check_map(c):
    page(c, FULL, 2.6)
    x0, w, top, h = 0.3, 1.75, 5.35, 0.92
    for j, t in enumerate((("weak base,", "nucleophile"), ("solvent", "only"), ("strong", "base"))):
        words(c, x0 + w * (j + 0.5), top + 0.85, t[0], "mutedtext")
        words(c, x0 + w * (j + 0.5), top + 0.4, t[1], "mutedtext")
        for i in range(5):
            c.rounded_rect(x0 + w * j + 0.05, top - h * (i + 1) + 0.05, x0 + w * (j + 1) - 0.05, top - h * i - 0.05, 0.08, fill="white", color="light", width=0.8)
    for k, (letter, name, j, partner) in enumerate(FLASKS):
        p = (x0 + w * (j + 0.5), top - h * (BROMIDES.index(name) + 0.5))
        y = 5.35 - 2.0 * k
        for q in (p, (6.7, y)):
            c.circle(q, 0.28, fill=tint(CENTRE, 0.75), color=CENTRE, width=1.0)
            words(c, *q, letter)
        put_sk(c, name, 7.5 if k else 7.7, y, 0.62)
        words(c, 9.75, y, "and " + partner, IN, "right")

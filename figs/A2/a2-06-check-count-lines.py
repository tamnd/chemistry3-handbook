"""A2, Chapter 6, fig:cnm-check-count. Six molecules for counting. The program knows all counts but that of camphor, whose two CH3 on one carbon no mirror joins."""

from _a2 import GREY, page, tint
from _a2_06 import carbon_kinds, draw, turned, words

from chb.figlib import FULL, figure

H = 2.95
SIX = (("propan-2-ol", "propan-2-ol", 2), ("cyclohexanone", "cyclohexanone", 4), ("anisole", "methoxybenzene", 5),
       ("ethylbenzene", "ethylbenzene", 6), ("camphor", "camphor", 9), ("naphthalene", "naphthalene", 3))        # camphor: 9 by neighbours only, 10 in truth
assert all(len(carbon_kinds(turned(r))) == n for r, _, n in SIX)


@figure("a2-06-check-count-lines", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six molecules with their names: propan-2-ol, cyclohexanone, methoxybenzene, ethylbenzene, camphor and naphthalene.")
def check_count(c):
    page(c, FULL, H)
    for k, (record, name, _) in enumerate(SIX):
        x, y = 2.24 + 4.49 * (k % 3), 5.65 - 3.75 * (k // 3)
        c.rounded_rect(x - 2.1, y - 1.75, x + 2.1, y + 1.75, 0.1, color=GREY, width=0.7, fill=tint(GREY, 0.97))
        draw(c, record, x, y + 0.3, 0.72)
        words(c, x, y - 1.45, name)

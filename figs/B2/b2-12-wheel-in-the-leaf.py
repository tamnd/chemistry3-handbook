"""B2, Chapter 12: the ring of an animal and the ring of a leaf."""

import math

from _b2_12 import LEAF, PROTON, atp, lines, page, panel, proton, tint, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-12-wheel-in-the-leaf", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rings seen from above. The left one has 8 teeth, and each tooth holds an H+. The right one has 14 teeth with an H+ each. Under both stands: one turn, 3 ATP. "
            "For one ATP the left ring takes 2.7 H+, and the right one takes 4.7.")
def wheel(c):
    page(c, FULL, H)
    for x0, n, name, ink in ((0.1, 8, "an animal: 8 teeth", "#6B7280"), (6.85, 14, "a leaf: 14 teeth", LEAF)):
        panel(c, x0, 0.1, x0 + 6.5, 6.75, ink, 0.97)
        words(c, x0 + 3.25, 6.35, name, ink)
        x, y, r = x0 + 2.25, 3.35, 0.72 + 0.06 * n
        c.circle((x, y), r - 0.25, fill="white", color=ink, width=0.9)
        for k in range(n):
            a = math.radians(90 - 360 * k / n)
            p = (x + r * math.cos(a), y + r * math.sin(a))
            c.circle(p, 0.25, fill=tint(ink, 0.55), color=ink, width=1.0)
            proton(c, x + (r + 0.42) * math.cos(a), y + (r + 0.42) * math.sin(a), 0.12)
        turn = [(x + 0.55 * math.cos(math.radians(a)), y + 0.55 * math.sin(math.radians(a))) for a in range(200, -80, -10)]
        c.path(turn, color=PROTON, width=1.4, arrow="->")
        for k in range(3):
            atp(c, x0 + 5.35, 4.95 - 0.75 * k, 0.24, "")
        words(c, x0 + 5.35, 5.6, "one turn")
        lines(c, x0 + 5.35, 1.75, ["for one ATP", f"{n / 3:.1f} H⁺"], PROTON)
        words(c, x0 + 5.35, 2.85, "3 ATP")

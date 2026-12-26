"""B2, Chapter 9: closed step."""

from _b2_09 import GREY, INK, NITROGEN, WRONG, level, page, step, words
from chb.figlib import FULL, figure


@figure("b2-09-closed-step", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two rows of four vessels joined by enzymes 1, 2 and 3, with an arrow in and an arrow out. On the left all four levels "
            "are low and equal. On the right enzyme 3 has a fifth of its strength, and the level before it is nine times as high, "
            "while the other levels are the same. The arrows are equally wide in both rows.")
def closed_step(c):
    page(c, FULL, 2.3)
    for x0, f, t in ((0.55, 1.0, "all enzymes at full strength"), (7.35, 0.2, "enzyme 3 at a fifth")):
        words(c, x0 + 2.75, 5.35, t, GREY if f == 1 else WRONG)
        for k in range(4):
            x = x0 + 1.55 * k
            s = 0.1 / ((f if k == 2 else 1.0) - 0.1)
            level(c, x, 1.5, 0.85, 3.2, 0.85 * s, WRONG if s > 0.5 else NITROGEN)
            c.arrow((x - 0.6 if k else x - 0.45, 1.05), (x - 0.02, 1.05), color=NITROGEN, width=2.0)
            words(c, x + 0.42, 1.05, "ABCD"[k])
            if k < 3:
                step(c, x + 1.2, 2.2, k + 1, WRONG if f < 1 and k == 2 else INK)
        c.arrow((x0 + 5.55, 1.05), (x0 + 6.05, 1.05), color=NITROGEN, width=2.0)
    words(c, 6.73, 0.4, "the same flow in both rows: a tenth of the greatest speed of a healthy enzyme")

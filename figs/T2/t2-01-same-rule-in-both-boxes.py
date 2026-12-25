"""T2, Chapter 1, fig:stw-same-rule-in-both-boxes. The crowded box and the thin box, each with half of its molecules on the way to each side."""

from _t2 import GREY, MOLECULES, WATER, words
from _t2_01 import BACK, MARK, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-same-rule-in-both-boxes", size=(FULL, 2.3), kind="particles",
        alt="Two boxes. In the crowded one five molecules have an arrow to the left and five to the right. In the thin one two have "
            "an arrow to the left and two to the right.")
def views(c):
    page(c, FULL, 2.3)
    for x, n, name in ((0.9, 5, "ten molecules"), (7.4, 2, "four molecules")):
        rect(c, x, 1.4, x + 5.2, 4.75, colour=GREY, fill=MOLECULES, k=0.88 if n == 5 else 0.95, width=0.9, layer=BACK)
        words(c, x + 2.6, 5.15, name)
        for i in range(n):
            y = 1.75 + 0.66 * i if n == 5 else 2.4 + 1.3 * i
            for s in (-1, 1):
                u = x + 2.6 + 0.55 * s
                c.circle((u, y), 0.17, fill=MOLECULES if s > 0 else WATER, color=MOLECULES if s > 0 else WATER, width=0.7, layer=MARK)
                c.arrow((u + 0.27 * s, y), (u + 1.5 * s, y), color=MOLECULES if s > 0 else WATER, width=1.3)
        words(c, x + 1.3, 0.95, f"left: {n}", colour=WATER)
        words(c, x + 3.9, 0.95, f"right: {n}", colour=MOLECULES)
    words(c, 6.73, 0.4, "one half to each side, in both boxes")

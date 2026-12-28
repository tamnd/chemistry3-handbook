"""Q2, Chapter 12, fig:err-in-a-list. The 74 molecules by kind, and the boxes that stay empty."""
from _q2_12 import COLORS, FULL, KINDS, PLURAL, STRUT, card, figure, lines, mark, of, page


@figure("q2-12-what-is-in-a-list", size=(FULL, 3.1), kind="drawing",
        alt="Six boxes with marks for the molecules of each kind: 10 alkanes, 10 alkenes, 7 with a benzene ring, 15 alcohols, 11 ketones, 21 esters. Below them six empty boxes: with nitrogen, acids, ions, two groups that touch, longer than twelve carbon atoms, metals.")
def chart(c):
    page(c, FULL, 3.1)
    for i, k in enumerate(KINDS):
        x, y = 0.1 + 4.5 * (i % 3), 5.75 - 2.0 * (i // 3)
        card(c, x, y, x + 4.26, y + 1.85, color=COLORS[k])
        n = len(of(k))
        lines(c, x + 0.2, y + 1.5, PLURAL[k], pos="right")
        lines(c, x + 4.06, y + 1.5, str(n), pos="left", color="muted")
        for m in range(n):
            mark(c, (x + 0.3 + 0.365 * (m % 11), y + 0.9 - 0.45 * (m // 11)), k, r=0.1)
    for i, words in enumerate(("with nitrogen", "acids", "ions", "two groups that touch", "longer than 12 C atoms", "metals")):
        x, y = 0.1 + 4.5 * (i % 3), 1.95 - 1.75 * (i // 3)
        card(c, x, y, x + 4.26, y + 1.6, color="muted", dash="dashed")
        lines(c, x + 2.13, y + 1.05, words)
        lines(c, x + 2.13, y + 0.45, "0", color="muted")

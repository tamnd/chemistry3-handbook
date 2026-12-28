"""Q2, Chapter 12, fig:err-whom-check. Four gaps between a program and a table, with a hint each."""
from _q2_12 import FULL, STRUT, card, figure, lines, num, page


@figure("q2-12-check-whom-to-doubt", size=(FULL, 3.0), kind="drawing",
        alt="Four cards. A: table minus 12, three different methods minus 21, minus 20 and minus 22, and the table names no source. B: table minus 30, cheap method minus 18, better method minus 29. C: table 8.0 plus or minus 1.5, computed 9.1. D: table minus 44, a liquid, computed minus 5, one molecule in the gas.")
def chart(c):
    page(c, FULL, 3.0)
    cards = (("A", "table: $-12$, no source given", "three different methods:", "$-21$, $-20$ and $-22$"), ("B", "table: $-30 \\pm 1$", "cheap method: $-18$", "better method: $-29$"),
             ("C", "table: $8.0 \\pm 1.5$", "computed: 9.1", ""), ("D", "table: $-44$, for the liquid", "computed: $-5$,", "for one molecule in the gas"))
    for i, (n, *words) in enumerate(cards):
        x, y = 0.1 + 6.73 * (i % 2), 3.95 - 3.65 * (i // 2)
        card(c, x, y, x + 6.53, y + 3.4, color="muted")
        lines(c, x + 0.4, y + 2.95, n, color="muted")
        lines(c, x + 3.26, y + 2.35, *[w for w in words if w], step=0.65)

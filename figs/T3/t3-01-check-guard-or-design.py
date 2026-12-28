"""T3, Chapter 1, fig:www-check-guard-or-design. Six measures of an invented dye works, in no order."""

from _t3 import MASS, page, says, tint, words
from chb.figlib import FULL, figure


@figure("t3-01-check-guard-or-design", size=(FULL, 2.6), kind="drawing",
        alt="Six cards. A filter on the chimney. A dye that clings better to the cloth. A wall round the pond. The solvent is "
            "collected and used again. A way to the dye without the heavy metal. A test well at the fence.")
def views(c):
    page(c, FULL, 2.6)
    cards = [["a filter", "on the chimney"], ["a dye that clings", "better to the cloth"], ["a wall", "round the pond"], ["the solvent is collected", "and used again"],
             ["a way to the dye", "without the heavy metal"], ["a test well", "at the fence"]]
    for i, t in enumerate(cards):
        x, y = 2.35 + 4.4 * (i % 3), 4.7 - 2.6 * (i // 3)
        c.rounded_rect(x - 2.1, y - 1.05, x + 2.1, y + 1.15, 0.15, color=MASS, width=1.0, fill=tint(MASS, 0.93))
        c.circle((x - 1.7, y + 0.75), 0.24, fill="#FFFFFF", color="ink", width=0.9)
        words(c, x - 1.7, y + 0.75, "abcdef"[i])
        words(c, x, y - 0.15, t)
    says(c, 13.2, 0.4, "invented")

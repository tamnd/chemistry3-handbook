"""T3, Chapter 12, fig:gwr-check-which-sieve. Six invented substances as six cards. The answers stand in the solutions."""

from _t3 import MASS, page, tint, words

from chb.figlib import FULL, figure


@figure("t3-12-check-which-sieve", size=(FULL, 2.4), kind="drawing",
        alt="Six cards. 1: not on the list, no data. 2: on the list, with data. 3: not on the list, with data. 4: not on the list, "
            "no data. 5: on the list, no data. 6: not on the list, with data.")
def views(c):
    page(c, FULL, 2.4)
    for i, (listed, data) in enumerate(((0, 0), (1, 1), (0, 1), (0, 0), (1, 0), (0, 1))):
        x, y = 2.35 + 4.38 * (i % 3), 4.5 - 2.75 * (i // 3)
        c.rounded_rect(x - 2.0, y - 1.15, x + 2.0, y + 1.15, 0.15, color=MASS, width=1.1, fill=tint(MASS, 0.94))
        words(c, x, y + 0.7, f"substance {i + 1}", colour=MASS)
        words(c, x, y + 0.0, "on the list" if listed else "not on the list", colour="ink")
        words(c, x, y - 0.6, "data are there" if data else "no data", colour="ink")

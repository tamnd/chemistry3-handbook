"""E3, Chapter 12, fig:mbc-carbon-count. Where the six carbon atoms of a glucose are at the end of each way."""

from _e3_12 import (
    ACID,
    ALCOHOL,
    FULL,
    WATER,
    arrow,
    carbon,
    figure,
    page,
    panel,
    row,
    words,
)


@figure("e3-12-carbon-count", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Three rows. At the left of each row six black dots stand for the carbon of glucose. On the way to lactic acid all six "
            "dots stay. On the way to alcohol four dots stay and two rings go up. With oxygen all six are rings.")
def carbon_count(c):
    page(c, FULL, 2.6)
    words(c, 2.0, 6.1, "at the start")
    words(c, 8.6, 6.1, "at the end")
    for y, name, color, stay, says in ((5.0, "to lactic acid", ACID, 6, "all six stay"), (3.1, "to alcohol", ALCOHOL, 4, "two leave, a third"), (1.2, "with oxygen", WATER, 0, "all six leave")):
        panel(c, 0.2, y - 0.75, 13.26, y + 0.75, color, 0.95)
        row(c, 2.0, y, 6)
        arrow(c, (3.35, y - 0.2), (6.35, y - 0.2), color)
        words(c, 4.85, y + 0.25, name, color=color)
        if stay:
            for k in range(2):
                row(c, 7.55 + 1.2 * k * (stay / 6) ** 0.5, y - 0.15, stay // 2)
        for k in range(6 - stay):
            carbon(c, (9.55 if stay else 7.2) + 0.42 * k, y + (0.3 if stay else 0.1), True)
        words(c, 11.75, y, says)

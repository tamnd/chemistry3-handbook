"""M3, Chapter 5, fig:idx-lab-sheet. The empty sheet for the coins, three tries for each form."""

from _propmap import BACK, FULL, figure, page, say


@figure("m3-05-lab-coins-against-folds", size=(FULL, 2.9), kind="graph",
        alt="An empty sheet. Upward the number of coins from 0 to 20. Along the bottom the three forms, flat, two folds and waves, each with places for three tries. No points are drawn.")
def sheet(c):
    page(c, FULL, 2.9)
    y = lambda n: 1.5 + n * 0.255
    for n in range(21):
        c.segment((1.6, y(n)), (12.9, y(n)), color="light", width=0.8 if n % 5 == 0 else 0.35, layer=BACK)
        if n % 5 == 0:
            say(c, 1.45, y(n), str(n), pos="left")
    c.path([(1.6, 1.5), (1.6, 6.85)], color="ink", width=0.9, arrow="->")
    c.segment((1.6, 1.5), (12.9, 1.5), color="ink", width=0.9)
    say(c, 0.5, 7.1, "coins on the bridge just before it touches the table", pos="right")
    for i, form in enumerate(("flat", "two folds", "waves of 1 cm")):
        for k in range(3):
            x = 2.4 + 3.77 * i + 1.1 * k
            c.segment((x, 1.5), (x, y(20)), color="muted", width=0.6, dash="dashed", layer=BACK)
            say(c, x, 1.18, str(k + 1), color="mutedtext")
        say(c, 3.5 + 3.77 * i, 0.55, form)

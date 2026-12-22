"""P1, Chapter 1, fig:ato-lab-sheet. The first simulated row of twenty coins, and the place of the walker under it."""

from _p1_01 import GRAIN, MARK, STOPS, coin_rows

from chb.figlib import FULL, figure, tint

ROW = coin_rows()[0]
PLACE = [sum(ROW[:k]) for k in range(21)]
assert [PLACE[k] for k in STOPS] == [4, 3, 6, 6]


@figure("p1-01-lab-sheet", size=(FULL, 2.7), kind="drawing",
        alt="A row of twenty coins, each with H or T. Below it a line goes up one step for each H and down one step for "
            "each T. Circles mark the place after 4, 9, 16 and 20 coins: 4, 3, 6 and 6.")
def lab_sheet(c):
    d, h, top = 1.0, 0.55, 5.6
    for k, s in enumerate(ROW, 1):
        c.circle((k * d, top), 0.42, fill=tint(GRAIN, 0.65) if s > 0 else "white", color=GRAIN, width=0.8)
        c.text((k * d, top), "H" if s > 0 else "T")
        if k in STOPS:
            c.text((k * d, top + 0.85), str(k), color=MARK)
    c.text((0.3, top + 0.85), "coins", pos="left", color=MARK)
    c.text((0.3, top), "the row", pos="left")
    for v in (0, 2, 4, 6):
        c.segment((0.5, v * h), (20.6, v * h), color="light", width=0.6)
        c.text((0.3, v * h), str(v), pos="left")
    c.text((-0.6, 3 * h), "place", pos="left")
    c.path([(k * d + 0.5, p * h) for k, p in enumerate(PLACE)], color="ink", width=1.1)
    for k in STOPS:
        c.segment((k * d + 0.5, top - 0.6), (k * d + 0.5, PLACE[k] * h + 0.45), color=MARK, dash="dotted", width=0.8)
        c.circle((k * d + 0.5, PLACE[k] * h), 0.4, fill="white", color=MARK, width=1.2)
        c.text((k * d + 0.5, PLACE[k] * h), str(PLACE[k]), color=MARK)

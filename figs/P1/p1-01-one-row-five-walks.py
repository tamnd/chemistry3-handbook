"""P1, Chapter 1, fig:ato-one-row-five-walks. The first simulated row of the lab, cut into five walks of four coins."""

from _p1_01 import GRAIN, MARK, coin_rows

from chb.figlib import FULL, figure, tint

ROW = coin_rows()[0]
PIECES = [ROW[k:k + 4] for k in range(0, 20, 4)]
PLACES = [sum(p) for p in PIECES]
assert len(PLACES) == 5 and sum(PLACES) == sum(ROW) == 6


def signed(v):
    return "0" if v == 0 else f"{v:+d}".replace("-", "\u2212")


@figure("p1-01-one-row-five-walks", size=(FULL, 1.75), kind="drawing",
        alt="A row of twenty coins with H or T, cut into five pieces of four. Under each piece is the place where a walk of "
            "these four coins ends, and the square of the place.")
def five_walks(c):
    for i, piece in enumerate(PIECES):
        x = 2.65 * i
        for k, s in enumerate(piece):
            c.circle((x + 0.58 * k, 2.0), 0.26, fill=tint(GRAIN, 0.65) if s > 0 else "white", color=GRAIN, width=0.8)
            c.text((x + 0.58 * k, 2.0), "H" if s > 0 else "T")
        c.path([(x - 0.3, 1.55), (x - 0.3, 1.4), (x + 2.04, 1.4), (x + 2.04, 1.55)], color=MARK, width=1.1)
        c.text((x + 0.87, 0.95), signed(PLACES[i]), color=MARK)
        c.text((x + 0.87, 0.4), str(PLACES[i] ** 2))
        if i:
            c.segment((x - 0.45, 0.1), (x - 0.45, 2.5), color="muted", dash="dashed", width=0.8)
    c.text((-0.55, 0.95), "place", pos="left", color=MARK)
    c.text((-0.55, 0.4), "its square", pos="left")

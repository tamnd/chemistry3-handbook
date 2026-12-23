"""B1, Chapter 1, fig:cel-room. Mean proteins at their mean distance, to scale, with the row of water molecules between two of them."""

from _b1 import STRUT, page
from _b1_01 import ACROSS, COUNT, WATER_WIDTH, WET, ball, bar

from chb.figlib import FULL, figure

FAR = COUNT["spacing"]
GAP = FAR - ACROSS
IN_ROW = round(GAP / WATER_WIDTH)
assert abs(FAR - 6.7) < 0.05 and abs(GAP - 2.5) < 0.06 and IN_ROW == 9
S = 0.62                                              # cm for 1 nm


@figure("b1-01-room-between-neighbours", size=(FULL, 2.0), kind="particles",
        alt="Three large balls in a row, each 4.2 nm wide. From the middle of one to the middle of the next it is 6.7 nm. In the gap of 2.5 nm between two balls lie nine small circles in a row, molecules of water.")
def f(c):
    page(c, FULL, 2.0)
    y, r = 2.6, ACROSS / 2 * S
    xs = [6.73 + S * FAR * k for k in (-1, 0, 1)]
    for x in xs:
        ball(c, x, y, r)
        c.circle((x, y), 0.05, fill="ink", color=None)
    w = GAP * S / IN_ROW
    for a in xs[:2]:
        for i in range(IN_ROW):
            c.circle((a + r + w * (i + 0.5), y), WATER_WIDTH / 2 * S, n=24, fill=WET, color=None)
    top = y + r + 0.55
    for x in xs[1:]:
        c.segment((x, y + 0.1), (x, top + 0.12), color="muted", width=0.7, dash="dashed")
    c.arrow((xs[1], top), (xs[2], top), both=True)
    c.text(((xs[1] + xs[2]) / 2, top), STRUT + "6.7 nm", pos="above", gap=2)
    low = y - r - 0.3
    for x in (xs[0] - r, xs[0] + r, xs[1] - r):
        c.segment((x, y - (0.15 if x < xs[0] + r + 0.1 else 0.2)), (x, low - 0.12), color="muted", width=0.7, dash="dashed")
    c.arrow((xs[0] - r, low), (xs[0] + r, low), both=True)
    c.text((xs[0], low), STRUT + "4.2 nm", pos="below", gap=2)
    c.arrow((xs[0] + r, low), (xs[1] - r, low), both=True)
    c.text(((xs[0] + xs[1]) / 2, low), STRUT + "2.5 nm", pos="below", gap=2)
    bar(c, 9.3, 0.4, 2 * S, "2 nm")

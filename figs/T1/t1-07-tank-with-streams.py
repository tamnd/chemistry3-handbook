"""T1, Chapter 7, Section 4. The flash of the chapter: a tank, three streams and their table."""

from _t1 import MASS, arrow, page, words
from _t1_07 import BETA, X, Y, tank
from _t1_flowsheet import Streams, diamond

from chb.figlib import FULL, figure

H = 2.7
V, L = 100 * BETA, 100 * (1 - BETA)
DATA = Streams({1: {"propane": 50, "butane": 50}, 2: {"propane": V * Y, "butane": V * (1 - Y)}, 3: {"propane": L * X, "butane": L * (1 - X)}})
DATA.close([1], [2, 3])
assert [round(v, 1) for v in (V, L, V * Y, L * X)] == [48.6, 51.4, 32.6, 17.4]


@figure("t1-07-tank-with-streams", size=(FULL, H), kind="drawing",
        alt="On the left a tall tank at 20 degrees Celsius and 4.2 bar with liquid at the bottom. Stream 1, the feed, enters from the left, stream 2, the vapour, leaves at the top and stream 3, the liquid, at the bottom. On the right a table in moles for each second. Stream 1: propane 50.0, butane 50.0, sum 100.0. Stream 2: 32.6, 15.9 and 48.6. Stream 3: 17.4, 34.1 and 51.4.")
def way(c):
    page(c, FULL, H)
    tank(c, 2.6, 1.0, 4.7, 5.8, 0.4, r=0.5)
    words(c, 3.65, 4.1, ["20 °C", "4.2 bar"])
    for n, pts, at, text, tx, ty in ((1, [(0.2, 3.4), (2.5, 3.4)], (1.2, 3.4), "feed", 1.2, 3.95), (2, [(3.65, 5.8), (3.65, 6.35), (6.6, 6.35)], (5.1, 6.35), "vapour", 5.1, 5.8),
                                     (3, [(3.65, 1.0), (3.65, 0.45), (6.6, 0.45)], (5.1, 0.45), "liquid", 5.1, 1.0)):
        arrow(c, pts, colour=MASS, width=1.6)
        diamond(c, *at, n)
        words(c, tx, ty, text)
    DATA.table(c, (7.2, 4.5), ["propane", "butane"], digits=1, height=0.6)
    words(c, 9.8, 5.0, "mol/s", colour="mutedtext")

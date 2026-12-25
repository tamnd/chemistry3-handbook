"""S2, Chapter 11, fig:jrn-lab-game-board. The board of the game: five sheets with their names, and twenty drops on the sea."""

from _s2 import MAIN, TABLE, Art, box, drop, page
from _s2_11 import sheet, way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-lab-game-board", size=(FULL, 3.4), kind="drawing",
        alt="Five sheets of paper on a table, with the words sea, air, cloud, hill and river. Twenty paper drops lie on the sheet with the word sea. "
            "Arrows with words go from sheet to sheet: evaporate from the sea to the air, condense from the air to the cloud, fall from the cloud to the "
            "river, freeze from the cloud to the hill, melt from the hill to the river. A last arrow goes from the river to the sea and has no word.")
def lab_game_board(c):
    page(c, FULL, 3.4)
    h = 2.54 * 3.4 - 0.05
    Art(c).shape(box(0.05, 0.05, 13.4, h, 0.3), TABLE, "#C9B99C", 1.0)
    sheet(c, (11.3, 1.95), 3.6, 3.1, "sea")
    sheet(c, (11.5, 7.1), 2.6, 1.8, "air")
    sheet(c, (5.2, 7.1), 2.6, 1.8, "cloud")
    sheet(c, (1.6, 4.3), 2.4, 1.8, "hill")
    sheet(c, (5.2, 1.5), 2.6, 1.8, "river")
    for k in range(20):
        drop(Art(c), (9.95 + 0.66 * (k % 5) + 0.12 * (k // 5 % 2), 2.95 - 0.52 * (k // 5)), 0.21, "#8CC8E8", "#1F557D")
    way(c, [(11.4, 3.65), (11.4, 6.05)])
    way(c, [(10.1, 7.1), (6.6, 7.1)])
    way(c, [(3.8, 6.6), (2.6, 6.3), (1.8, 5.3)])
    way(c, [(5.2, 6.1), (5.2, 2.5)])
    way(c, [(1.7, 3.3), (2.3, 2.0), (3.8, 1.5)])
    way(c, [(6.6, 1.4), (9.4, 1.4)], "#3D66A8")
    for p, t in (((11.4, 4.75), "evaporate"), ((8.35, 7.1), "condense"), ((2.65, 6.35), "freeze"), ((5.2, 4.3), "fall"), ((2.2, 2.3), "melt")):
        w = max(1.02, 0.2 + 0.125 * len(t))
        a = Art(c, p)
        a.shape(box(-w, -0.29, w, 0.29, 0.14), "#FFF3C4", "#C9B99C", 1.0)
        a.word((0, -0.02), t, size="large")
    c.path(box(0.05, 0.05, 13.4, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)

"""T4, Chapter 11, fig:btx-share-that-comes-back. The first material after n rounds, for two losses."""

from _t4_11 import RIGHT, WRONG, f, figure, page, plot, tint, words

H, W = 3.0, 4.92
assert round(0.4**3, 2) == 0.06 and round(0.86**3, 2) == 0.64


@figure("t4-11-share-that-comes-back", size=(W, H), kind="graph", aspect="auto",
        alt="Share of the first material left against rounds from 0 to 8. With a loss of 14 percent the points fall slowly to 30 percent after 8 rounds. With a loss of 60 percent they are at 40, 16 and 6 percent after three rounds.")
def draw(c):
    page(c, W, H)
    at = plot(c, (1.7, 1.45, 11.9, 6.9), (0, 8), (0, 100), xticks=range(9), yticks=range(0, 101, 20), xlabel="rounds", ylabel="first material still there, in percent")
    for loss, ink, u, v in ((14, RIGHT, 5.1, 62), (60, WRONG, 2.4, 20)):
        pts = [at(n, 100 * (1 - loss / 100) ** n) for n in range(9)]
        c.path(pts, color=ink, width=1.2)
        for p in pts:
            c.circle(p, 0.09, color=ink, width=0.8, fill=tint(ink, 0.3))
        words(c, *at(u, v), f"loss of {loss} percent in each round", pos="right", colour=ink, gap=0)

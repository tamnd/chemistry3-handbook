"""T4, Chapter 11, fig:btx-round-after-round. The share that has left as para-xylene after n rounds. On screen the interactive round-after-round."""

from _t4_11 import GREY, PARA, figure, out_after, page, plot, words

H, W = 3.0, 4.92


@figure("t4-11-round-after-round", size=(W, H), kind="graph", aspect="auto",
        alt="Two curves of points against the number of rounds from 0 to 12. The upper one, for 24 percent a round, reaches 75 percent after five rounds and 94 after ten. The lower one, for 16.8 percent a "
            "round, reaches 60 percent after five and 84 after ten.")
def draw(c):
    page(c, W, H)
    at = plot(c, (1.3, 1.35, 11.4, 6.5), (0, 12), (0, 100), (0, 2, 4, 6, 8, 10, 12), (0, 25, 50, 75, 100), "rounds", "percent of the feed that has left as para", grid=True, ytick=str)
    for s, ink in ((0.24, PARA), (0.168, GREY)):
        pts = [at(n, 100 * out_after(n, s)) for n in range(13)]
        c.path(pts, color=ink, width=1.2, dash="dashed" if ink == GREY else "solid")
        for p in pts:
            c.point(p, color=ink, r=2.8)
    for n in (5, 10):
        x, y = at(n, 100 * out_after(n, 0.24))
        words(c, x - 0.05, y + 0.38, str(round(100 * out_after(n, 0.24))), pos="left", colour=PARA, gap=0)
    words(c, at(3.4, 0)[0], at(0, 71)[1], "all para taken", pos="left", colour=PARA)
    words(c, at(7.2, 0)[0], at(0, 60)[1], r"70 \% of the para taken", pos="right", colour=GREY)

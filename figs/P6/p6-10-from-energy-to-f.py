"""P6, Chapter 10, fig:vir-from-energy. The energy of the pair, and the factor less one at 300 K."""

from _p6_10 import ENERGY, FACTOR, FULL, GREY, SMOOTH, area, arrow, f_smooth, graph, page, smooth_energy, words

from chb.figlib import figure


@figure("p6-10-from-energy-to-f", size=(FULL, 2.6), kind="graph",
        alt="Two graphs side by side against the distance. Left: the energy with its steep wall and its valley of minus 118 "
            "kelvin. Right: the factor less one. It is minus one where the wall is, and a hill of 0.48 where the valley is.")
def fig(c):
    page(c, FULL, 2.6)
    g = graph(c, (1.4, 1.3, 6.0, 5.4), (0.2, 0.8), (-200, 400), (0.2, 0.4, 0.6, 0.8), (-200, 0, 200, 400), "distance $r$ / nm", "$u(r)/k$ / K")
    c.segment(g(0.2, 0), g(0.8, 0), color=GREY, width=0.7)
    g.curve(smooth_energy, 0.3262, 0.8, color=ENERGY, width=2.0, n=400)
    words(c, *g(0.35, 300), "wall", pos="right", color=ENERGY)
    words(c, *g(0.44, -130), "valley", pos="right", color=ENERGY)
    arrow(c, (6.35, 3.4), (7.35, 3.4), color=GREY, width=1.6)
    f = graph(c, (8.5, 1.3, 13.0, 5.4), (0.2, 0.8), (-1.2, 0.8), (0.2, 0.4, 0.6, 0.8), (-1, -0.5, 0, 0.5), "distance $r$ / nm", "$f(r)$ at 300 K")
    area(c, f, lambda r: f_smooth(r, 300), 0.2, SMOOTH[0], False)
    area(c, f, lambda r: f_smooth(r, 300), SMOOTH[0], 0.8, True)
    c.segment(f(0.2, 0), f(0.8, 0), color=GREY, width=0.7)
    f.curve(lambda r: f_smooth(r, 300), 0.2, 0.8, color=FACTOR, width=2.0, n=500)
    words(c, *f(0.38, -0.6), "hole", pos="right", color=GREY)
    words(c, *f(0.48, 0.42), "hill", pos="right", color=FACTOR)

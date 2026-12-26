"""O3, Chapter 13: lab left or right."""

from _o3_13 import GREY, Graph, balls, computed, page, words
from chb.figlib import FULL, figure


@figure("o3-13-lab-left-or-right", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Two graphs of the share on the left in percent against the slant. The left one is empty, with three places for "
            "points. The right one has the model: open points that rise from 50 percent at 0 degrees to 90 percent at 50 degrees.")
def lab_left_or_right(c):
    page(c, FULL, 2.35)
    g = Graph(c, (0, 3), (0, 100), (1.3, 1.3, 4.6, 3.75), (), [(v, str(v)) for v in (0, 50, 100)], "your slant", "left, percent: your marble")
    for v, t in ((0.4, "straight"), (1.5, "slant"), (2.6, "twice")):
        words(c, g(v, 0)[0], 0.98, t)
        c.segment(g(v, 0), g(v, 100), color=GREY, width=0.5, dash="dotted")
    h = Graph(c, (-2, 52), (0, 100), (8.1, 1.3, 4.6, 3.75), range(0, 51, 10), [(v, str(v)) for v in (0, 50, 100)], "slant in degrees", "left, percent: our model")
    for q in (g, h):
        c.segment(q(q.xr[0], 50), q(q.xr[1], 50), color=GREY, width=0.6, dash="dashed")
    pts = [(s, 100 * balls.share(400, 298.15, s)) for s in range(0, 51, 10)]
    assert (round(pts[0][1]), round(pts[-1][1])) == (50, 90)
    c.path([h(*p) for p in pts], color="#8A6A2B", width=1.3)
    for p in pts:
        computed(c, *h(*p), colour="#8A6A2B", r=0.09)

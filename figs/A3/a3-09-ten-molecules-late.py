"""A3, Chapter 9, fig:clm-ten. Ten times from chance, and the hill of many."""

from _a3_09 import FIRST, GREY, UNDER, guest, model, np, page, plot, spot, tint, words
from chb.figlib import FULL, figure

H = 2.9


@figure("a3-09-ten-molecules-late", size=(FULL, H), kind="graph",
        alt="Above: ten vertical marks between about four and six minutes, not evenly spread. Below: a smooth hill with its middle at five minutes, "
            "made of a hundred thousand such times.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(12)
    stops = 200
    rest = lambda n: 1.5 + rng.gamma(rng.poisson(stops, n), 3.5 / stops)
    few, many = rest(10), rest(100000)
    f = plot(c, (0.9, 1.35, 12.9, 4.4), (3.5, 6.5), (0, 1.15), (3.5, 4, 4.5, 5, 5.5, 6, 6.5), x="time of arrival in minutes")
    n, e = np.histogram(many, 60, (3.5, 6.5))
    pts = [spot(f, (e[k] + e[k + 1]) / 2, n[k] / n.max()) for k in range(60)]
    c.polygon([(pts[0][0], 1.35), *pts, (pts[-1][0], 1.35)], fill=tint(FIRST, 0.75), color=None, layer=UNDER)
    c.path(pts, color=FIRST, width=1.6)
    words(c, 1.2, 3.8, "a hundred thousand molecules", FIRST, "right")
    for t in few:
        x = spot(f, t, 0)[0]
        c.segment((x, 5.0), (x, 5.75), color=FIRST, width=1.6)
        guest(c, x, 5.75)
    c.segment((0.9, 5.0), (12.9, 5.0), color=GREY, width=0.8)
    words(c, 1.2, 6.3, "ten molecules", FIRST, "right")
    model(c, 12.9, 6.9)

"""A3, Chapter 9, fig:clm-tail. One peak with a tail, and two lines at its foot."""

from _a3_09 import DISTURB, EXTRA, FIRST, GREY, TRACE, UNDER, lines, model, np, page, peak, pl, plot, spot, tint, words
from chb.figlib import FULL, figure

H = 2.9


@figure("a3-09-area-with-a-tail", size=(FULL, H), kind="graph",
        alt="At the left one peak with a long tail. At the right its foot, ten times enlarged. A flat line runs under the whole peak to the end of "
            "the tail. A second, slanting line goes from the start of the peak to a point in the tail where it is still over the base. The strip "
            "between the two lines and the rest of the tail is hatched. It is 6 percent of the area.")
def draw(c):
    page(c, FULL, H)
    shape = (5.0, 0.07, 1.0, 0.13)
    t = np.linspace(4.5, 6.6, 4201)
    y = peak(t, *shape)
    start, whole = 4.8, y.sum()
    at = lambda u: float(np.ravel(peak(u, *shape))[0])


    def lost(e):
        line = np.where((t > start) & (t < e), at(e) * (t - start) / (e - start), 0)
        return (line[t < e].sum() + y[t >= e].sum() + y[t <= start].sum()) / whole


    lo, hi = 5.2, 6.4
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lost(mid) > 0.06 else (lo, mid)
    end = lo
    high = at(end)
    line = lambda u: high * (u - start) / (end - start) if u < end else at(u)
    f = plot(c, (0.6, 1.35, 5.4, 6.3), (4.6, 6.4), (0, 1.1), (4.6, 5.0, 5.4, 5.8, 6.2), x="minutes")
    g = pl.Frame(c, (4.6, 6.4), (0, 0.11), box=(6.6, 1.35, 13.0, 6.3))
    g.axes("", "", xticks=(4.6, 5.0, 5.4, 5.8, 6.2), yticks=())
    words(c, 9.8, 0.5, "minutes")
    for h, top in ((f, 1.1), (g, 0.11)):
        us = np.linspace(4.6, 6.4, 500)
        ys = np.minimum(peak(us, *shape), top)
        c.polygon([spot(h, 4.6, 0), *h.pts(us, ys), spot(h, 6.4, 0)], fill=tint(FIRST, 0.72), color=None, layer=UNDER)
        strip = [spot(h, u, line(u)) for u in np.linspace(start, 6.3, 160)]
        c.polygon([spot(h, start, 0), *strip, spot(h, 6.3, 0)], fill=tint(DISTURB, 0.7), color=None, layer=UNDER)
        for part in (us < 5, us >= 5):
            inside = part & (peak(us, *shape) <= top)
            c.path(h.pts(us[inside], ys[inside]), color=TRACE, width=1.6)
        c.path([spot(h, start, 0), spot(h, end, high)], color=DISTURB, width=1.6, dash="densely dashed")
        c.path([spot(h, 4.6, 0), spot(h, 6.4, 0)], color=EXTRA, width=2.0)
    for u in np.arange(start + 0.03, 6.2, 0.03):
        c.segment(spot(g, u, 0), spot(g, u + 0.01, line(u)), color=DISTURB, width=0.6)
    c.polygon([spot(f, 4.6, 0), spot(f, 6.4, 0), spot(f, 6.4, 0.11), spot(f, 4.6, 0.11)], color=GREY, width=0.8)
    words(c, 9.9, 5.85, "the foot, ten times enlarged", "mutedtext", "right")
    lines(c, 10.45, 4.9, ["line 1 stops", "in the tail"], DISTURB, "right")
    c.arrow((10.9, 4.15), spot(g, end, high + 0.002), color=DISTURB, width=0.9)
    lines(c, 11.3, 3.2, ["line 2 waits", "for the end"], EXTRA, "right")
    c.arrow((12.3, 2.45), spot(g, 6.2, 0.002), color=EXTRA, width=0.9)
    model(c, 13.0, 7.0)

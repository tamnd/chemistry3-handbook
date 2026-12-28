"""M3, Chapter 13. Six years between 1842 and 1961 in which people learnt how things fail."""

from _m3 import BACK, CRACK, GREY, LINE, MARK, PULL, arrow, cross, page, rect, says, words
from _micro import cells, grains, starts

from chb.figlib import FULL, figure


@figure("m3-13-failing-by-year", size=(FULL, 3.6), kind="story",
        alt="A line of years from 1842 to 1961, drawn to scale, with a small picture for each of six years. 1842: an axle breaks "
            "near Versailles. 1870: Wöhler counts loads on axles. 1903: Ewing sees tiny cracks in grains. 1910: Basquin draws "
            "straight lines through lives. 1954: two jet airliners break up. 1961: Paris predicts the next step of a crack.")
def views(c):
    page(c, FULL, 3.6)
    Y = 4.55
    S = lambda year: 1.25 + 11.0 * (year - 1842) / 119
    c.path([(0.6, Y), (13.0, Y)], arrow="->", color=LINE, width=1.6)
    def icon(k, x, y):
        if k == 1842:
            rect(c, x - 0.75, y - 0.1, x - 0.06, y + 0.1, colour=LINE, fill="#9CA3AF")
            rect(c, x + 0.06, y - 0.17, x + 0.75, y + 0.03, colour=LINE, fill="#9CA3AF")
            for d, v in ((-0.62, 0), (0.62, -0.07)):
                rect(c, x + d - 0.09, y - 0.48 + v, x + d + 0.09, y + 0.48 + v, colour=LINE, fill="#4B5563")
            cross(c, x, y + 0.4, r=0.13)
        if k == 1870:
            rect(c, x - 0.8, y - 0.3, x - 0.3, y + 0.3, colour=LINE, fill="#9CA3AF")
            rect(c, x - 0.3, y - 0.09, x + 0.6, y + 0.09, colour=LINE, fill="#D1D5DB")
            c.arc((x + 0.1, y), 0.32, 210, 480, color=PULL, width=1.4, arrow="->")
            arrow(c, x + 0.58, y - 0.1, x + 0.58, y - 0.55, width=1.4)
        if k == 1903:
            polys = cells(starts(9, 1.6, 1.0, seed=3), 1.6, 1.0)
            grains(c, polys, x - 0.8, y - 0.5, frame=True)
            for d in (-0.2, 0.0, 0.2):
                c.segment((x + d - 0.18, y - 0.16), (x + d + 0.12, y + 0.18), color=CRACK, width=1.3, layer=MARK)
        if k == 1910:
            c.path([(x - 0.75, y + 0.5), (x - 0.75, y - 0.5), (x + 0.75, y - 0.5)], color=LINE, width=1.1)
            c.segment((x - 0.6, y + 0.4), (x + 0.6, y - 0.3), color=PULL, width=1.6)
            for u, v in ((-0.42, 0.24), (-0.12, 0.16), (0.12, -0.05), (0.42, -0.16)):
                c.circle((x + u, y + v), 0.06, fill=CRACK, color=CRACK, width=0.4, layer=MARK)
        if k == 1954:
            c.rounded_rect(x - 0.8, y - 0.5, x + 0.8, y + 0.5, 0.1, color=LINE, width=1.0, fill="#E5E7EB", layer=BACK)
            c.rounded_rect(x - 0.35, y - 0.25, x + 0.35, y + 0.25, 0.06, color=LINE, width=1.1, fill="#ffffff")
            c.path([(x + 0.34, y + 0.24), (x + 0.5, y + 0.3), (x + 0.6, y + 0.42), (x + 0.75, y + 0.46)], color=CRACK, width=1.6, layer=MARK)
        if k == 1961:
            p, _w = [(x - 0.75, y - 0.45)], 0.0
            for i in range(5):
                u, v = p[-1]
                p += [(u + 0.3, v), (u + 0.3, v + 0.06 + 0.06 * i)]
            c.path(p, color=CRACK, width=1.6)
    for year, up, dx, lines in ((1842, 1, 0.35, ["an axle breaks", "near Versailles"]), (1870, 0, 0, ["Wöhler counts", "loads on axles"]), (1903, 1, 0, ["Ewing sees tiny", "cracks in grains"]),
                                (1910, 0, 0, ["Basquin draws", "straight lines"]), (1954, 1, 0, ["two jet airliners", "break up"]), (1961, 0, -0.35, ["Paris predicts", "the next step"])):
        x, s = S(year), 1 if up else -1
        c.circle((x, Y), 0.11, fill=CRACK if year in (1842, 1954) else PULL, color="#ffffff", width=0.8, layer=MARK)
        c.segment((x, Y + 0.12 * s), (x, Y + 0.5 * s), color=GREY, width=1.0)
        x += dx
        if up:
            words(c, x, Y + 1.25, [rf"\textbf{{{year}}}", *lines])
            icon(year, x, Y + 2.75)
        else:
            words(c, x, Y - 1.25, [rf"\textbf{{{year}}}", *lines])
            icon(year, x, Y - 2.75)
    says(c, 3.4, 0.35, "drawn, years to scale")

"""F6, Chapter 12, fig:brd-bread-eaters. The table of Crookes as a graph: people on the left scale, acres on the right one."""

from _f6_12 import EATERS, FULL, GREY, LAND, SOURCE, WHEAT, Graph, figure, page, say


@figure("f6-12-bread-eaters", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph from 1870 to 1932. The left scale has bread-eaters, 0 to 1000 million, the right one acres, 0 to 300 million. Blue dots rise from 371 million people in 1871 to 746 million in 1931. Brown squares rise from 121 million acres to 264 million. "
            "The marks up to 1898 are filled, the later ones open. A dashed line at 263 million acres meets the last square.")
def eaters(c):
    page(c, FULL, 3.1)
    r = (1.5, 0.95, 12.1, 7.05)
    g, a = Graph(c, r, (1869, 1933), (0, 1000)), Graph(c, r, (1869, 1933), (0, 300))
    g.frame(range(0, 1001, 200), (1871, 1881, 1891, 1901, 1911, 1921, 1931))
    c.segment((r[2], r[1]), (r[2], r[3]), color=GREY, width=1.1)
    for v in range(0, 301, 60):
        c.segment((r[2], a.y(v)), (r[2] + 0.08, a.y(v)), color=GREY, width=1.0)
        say(c, r[2] + 0.15, a.y(v), str(v), pos="right", color=GREY)
    say(c, 0.05, 7.5, "bread-eaters, millions", pos="right", color=SOURCE)
    say(c, 13.4, 7.5, "acres that they need, millions", pos="left", color=WHEAT)
    c.path([(r[0], a.y(LAND)), (r[2], a.y(LAND))], color=WHEAT, width=1.4, dash="dashed")
    say(c, r[0] + 0.2, a.y(LAND) + 0.28, "all the land that he found: 263", pos="right", color=WHEAT)
    years = sorted(EATERS)
    for scale, k, colour in ((g, 0, SOURCE), (a, 1, WHEAT)):
        pts = [(scale.x(y), scale.y(EATERS[y][k])) for y in years]
        c.path(pts[:4], color=colour, width=1.2)
        c.path(pts[3:], color=colour, width=1.0, dash="dashed")
        for y, (u, v) in zip(years, pts, strict=True):
            full = EATERS[y][2] == "counted"
            if k:
                c.polygon([(u - 0.11, v - 0.11), (u + 0.11, v - 0.11), (u + 0.11, v + 0.11), (u - 0.11, v + 0.11)], color=colour, fill=colour if full else "white", width=1.3)
            else:
                c.circle((u, v), 0.12, n=30, color=colour, fill=colour if full else "white", width=1.3)
    c.segment((g.x(1898), r[1]), (g.x(1898), r[3]), color=GREY, width=0.8, dash="dotted")
    say(c, g.x(1898) - 0.12, 1.3, "behind him", pos="left", color=GREY)
    say(c, g.x(1898) + 0.12, 1.3, "ahead of him, by his sum", pos="right", color=GREY)
    say(c, g.x(1898) - 0.25, g.y(516.5) + 0.05, "516.5", pos="left", color=SOURCE)
    say(c, g.x(1898) - 0.25, a.y(183) + 0.12, "183", pos="left", color=WHEAT)
    say(c, g.x(1931) - 0.12, g.y(746.1) - 0.42, "746.1", pos="left", color=SOURCE)

"""A2, Chapter 3, fig:twp-m-plus-one. The height of M+1 in percent of M, and the heights of both peaks with 100 for the tallest."""

from _a2_03 import C13, FULL, GREY, MASS, STRUT, figure, page


@figure("a2-03-m-plus-one", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="A graph with the number of carbon atoms from 0 to 120 across and percent up. A thick straight line rises from 0 "
            "to 130 with 1.08 for each carbon atom. A thin line for M stays at 100 up to 92 carbon atoms and then falls. A "
            "thin dashed line for M+1 follows the thick line and stays at 100 from 93 on. Dotted lines show 10.8 percent for "
            "10 atoms.")
def m_plus_one(c):
    page(c, FULL, 2.95)
    x0, y0, w, h = 1.2, 1.25, 11.4, 5.4
    at = lambda n, v: (x0 + w * n / 120, y0 + h * v / 135)
    r = C13 / (1 - C13)
    for v in range(0, 121, 20):
        c.tick(at(0, v), (1, 0), length=5)
        c.text((x0 - 0.15, at(0, v)[1]), STRUT + str(v), pos="left", gap=0, color="mutedtext")
    for n in range(0, 121, 20):
        c.tick(at(n, 0), (0, 1), length=5)
        c.text((at(n, 0)[0], y0 - 0.38), STRUT + str(n), color="mutedtext")
    c.segment(at(0, 0), at(122, 0), color="ink", width=0.8)
    c.segment(at(0, 0), at(0, 135), color="ink", width=0.8)
    c.segment(at(0, 0), at(120, 120 * 100 * r), color=MASS, width=3.2)
    ns = [k / 2 for k in range(241)]
    c.path([at(n, 100 / max(1, n * r)) for n in ns], color="ink", width=1.1)
    c.path([at(n, 100 * n * r / max(1, n * r) - (2.2 if n * r < 1 else 0)) for n in ns if n > 2], color="ink", width=1.1, dash="dashed")
    c.text((at(24, 106)[0], at(24, 106)[1]), STRUT + "M in a printed spectrum")
    c.text((at(52, 100)[0], at(0, 30)[1]), STRUT + "M+1 in a printed spectrum", pos="right", gap=0)
    c.segment(at(54, 35), at(49, 49.5), color=GREY, width=0.7)
    c.text((at(76, 0)[0], at(0, 126)[1]), STRUT + "M+1 in percent of M", color=MASS)
    c.segment(at(92.5, 0), at(92.5, 100), color=GREY, width=0.9, dash="dotted")
    c.text((at(93.5, 0)[0], at(0, 12)[1]), STRUT + "from 93 on", pos="right", gap=0)
    c.segment(at(10, 0), at(10, 10.8), color=MASS, width=1.0, dash="dotted")
    c.segment(at(0, 10.8), at(10, 10.8), color=MASS, width=1.0, dash="dotted")
    c.text((at(12, 0)[0], at(0, 7.5)[1]), STRUT + "10 atoms, 10.8 percent", pos="right", gap=0, color=MASS)
    c.text((0.1, y0 + h + 0.25), STRUT + "percent", pos="right", gap=0)
    c.text((x0 + w / 2, 0.35), STRUT + "number of carbon atoms")

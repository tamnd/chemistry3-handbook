"""P6, Chapter 11, fig:rdf-first-shell. The neighbours of an argon atom for each nanometre, and their sum."""

from _p6_11 import ARGON, FACTOR, FULL, GREY, MARK, RHO, graph, neighbours, page, pi, through, under, words

from chb.figlib import figure


@figure("p6-11-count-the-first-shell", size=(FULL, 2.7), kind="graph",
        alt="Two graphs. Left: the neighbours for each nanometre against the distance; the area under the first hill, from "
            "0.32 to 0.519 nanometre, is coloured and marked 12.1. Right: the number of neighbours up to a distance; it rises "
            "from zero, passes 12.1 at 0.519 and reaches 54 at 0.85.")
def fig(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.3, 1.35, 6.1, 5.8), (0.2, 0.85), (0, 250), (0.2, 0.4, 0.6, 0.8), (0, 100, 200), "distance $r$ / nm", "neighbours for each nm")
    pts = [(x, 4 * pi * RHO * x * x * v) for x, v in ARGON if 0.2 <= x <= 0.85]
    through(c, f, pts, color=FACTOR)
    under(c, f, pts, 0.3, 0.519)
    total = neighbours(ARGON, RHO, 0, 0.519)
    assert round(total, 1) == 12.1
    words(c, f(0.43, 0)[0], f(0, 22)[1], "12.1", color=FACTOR)
    f = graph(c, (8.1, 1.35, 12.9, 5.8), (0.2, 0.85), (0, 60), (0.2, 0.4, 0.6, 0.8), (0, 12, 24, 36, 48, 60), "up to $r$ / nm", "neighbours")
    s, sums = 0.0, []
    for x, v in ARGON:
        s += 4 * pi * RHO * x * x * v * (ARGON[1][0] - ARGON[0][0])
        sums.append((x, s))
    through(c, f, sums, color=FACTOR)
    print("up to 0.85:", [round(v) for x, v in sums if abs(x - 0.85) < 0.0013])
    p = f(0.519, total)
    c.segment((p[0], 1.35), p, color=GREY, width=0.9, dash="dashed")
    c.segment((8.1, p[1]), p, color=GREY, width=0.9, dash="dashed")
    c.circle(p, 0.08, color=FACTOR, fill=FACTOR, layer=MARK)
    words(c, p[0] + 0.12, 1.65, "valley", pos="right")

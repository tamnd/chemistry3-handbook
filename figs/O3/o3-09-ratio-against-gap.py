"""O3, Chapter 9, fig:cuh-ratio-against-gap. The ratio against the gap between the passes at 25 degrees C, computed."""

from _o3_09 import GREY, computed, graph, math, page, ratio, say

from chb.figlib import FULL, figure

POINTS = ((1, "1.5"), (2, "2.2"), (4, "5"), (5.7, "10"), (7.3, "19"), (11.4, "99"), (17.1, "990"))
assert all(abs(ratio(g) / float(t) - 1) < 0.02 for g, t in POINTS)


@figure("o3-09-ratio-against-gap", size=(FULL, 2.6), kind="graph",
        alt="A graph. The ratio of the products on powers of ten from 1 to 1000 against the gap between the passes from 0 to 18 kilojoules "
            "per mole, at 25 degrees C. It is a straight line: 1 gives 1.5, 2 gives 2.2, 4 gives 5, 5.7 gives 10, 11.4 gives 99 and 17.1 "
            "gives 990.")
def views(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.6, 1.3, 9.4, 5.6), (0, 18), (-0.3, 3), "gap between the passes, kJ/mol", "ratio of the products, 25 °C", range(0, 19, 3), range(4), None, ["1", "10", "100", "1000"])
    f.curve(lambda g: math.log10(ratio(g)), 0, 18, color="accent", width=1.6)
    for g, t in POINTS:
        p = f(g, math.log10(ratio(g)))
        computed(c, *p, r=0.09)
        say(c, p[0] + (0.12 if g < 2 else -0.12), p[1] + (-0.2 if g < 2 else 0.24), t, pos="right" if g < 2 else "left", size="footnotesize")
    for k, (t, u) in enumerate((("gap", "ratio"), ("5.7", r"$10 : 1$"), ("11.4", r"$99 : 1$"), ("17.1", "about 1000 : 1"))):
        y = 5.2 - 0.55 * k
        say(c, 10.0, y, t, pos="right", color="ink" if k else "mutedtext")
        say(c, 11.0, y, u, pos="right", color="ink" if k else "mutedtext")
    c.segment((10.0, 4.92), (13.2, 4.92), color=GREY, width=0.6)
    say(c, 10.0, 2.5, "each 5.7 kJ/mol", pos="right", color="mutedtext")
    say(c, 10.0, 2.05, "is one more ten", pos="right", color="mutedtext")

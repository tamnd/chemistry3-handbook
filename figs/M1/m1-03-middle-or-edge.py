"""M1, Chapter 3, fig:avg-middle-edge. The 56 strips summed with the lower edge, the middle and the upper edge."""

from _m1_03 import FULL, GREY, LABEL, MASS, NUM, ROWS, Graph, bold, both, figure, mark, page, say, says, strips

SUMS = {how: both(strips(ROWS, how)) for how in ("lower", "middle", "upper")}
assert [round(v, -2) for v in SUMS["upper"]] == [17_900, 53_000] and [round(v, -2) for v in SUMS["middle"]] == [16_800, 50_000]


@figure("m1-03-middle-or-edge", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two small graphs with three rows each: lower edge, middle, upper edge. The number average goes from 15,700 to 16,800 to 17,900, and the certificate is at 18,310. The mass average goes from 47,100 to 50,000 to 53,000, and the certificate is at 53,070.")
def edges(c):
    page(c, FULL, 2.2)
    ys = {"lower": 3.7, "middle": 2.75, "upper": 1.8}
    for how, y in ys.items():
        say(c, 0.1, y, bold(how + " edge" if how != "middle" else "middle"), pos="right")
    for k, (x0, x1, lo, hi, step, ink, kind, words) in enumerate(((2.3, 7.3, 15_000, 19_000, 1000, NUM, "n", "number average, g/mol"), (8.1, 13.1, 46_000, 54_000, 2000, MASS, "w", "mass average, g/mol"))):
        g = Graph(c, (x0, 1.15, x1, 4.3), (lo, hi), (0, 1))
        g.frame((), range(lo + (k and step), hi + (k and 1), step))
        g.rule(LABEL[k], ink, dash="dashed", width=1.4)
        say(c, x0, 5.0, bold(words), pos="right", color=ink)
        c.path([(g.x(SUMS[h][k]), ys[h]) for h in ys], color=GREY, width=1.0)
        for h, y in ys.items():
            c.segment((x0, y), (x1, y), color="#E5E7EB", width=0.6)
            mark(c, g.x(SUMS[h][k]), y, kind, 0.12)
            up = h != "upper"
            say(c, g.x(SUMS[h][k]) + (0.18 if up else -0.2), y + (0.26 if up else -0.24), f"{round(SUMS[h][k], -2):,.0f}", pos="right" if up else "left", color=ink)
    c.segment((0.1, 0.25), (0.65, 0.25), color=GREY, width=1.4, dash="dashed")
    say(c, 0.8, 0.25, "the certificate: 18,310 and 53,070", pos="right", color=GREY)
    says(c, 13.1, 0.25, "computed")

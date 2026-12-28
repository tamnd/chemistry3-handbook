"""T2, Chapter 9, fig:dst-feed-too-high-too-low. The same two products with the feed on stage 5, 6 and 10."""

from _t2_09 import FULL, OUR, Column, curve, dot, frame, graph, page, rect, stairs, words

from chb.figlib import figure

CASES = [Column(feed=f) for f in (5, 6, 10)]
assert [round(k.n, 1) for k in CASES] == [12.2, 11.7, 14.3]


@figure("t2-09-feed-too-high-too-low", size=(FULL, 2.75), kind="graph",
        alt="Three squares with steps. With the feed on stage 5 one step goes to the lower line too early and is small. With the feed on "
            "stage 6 all steps are as large as possible. With the feed on stage 10 four steps stay on the upper line beyond the feed "
            "and get smaller and smaller.")
def views(c):
    page(c, FULL, 2.75)
    side = 3.9
    for k, (col, name) in enumerate(zip(CASES, ("too high", "right", "too low"), strict=True)):
        x, y = 0.4 + k * 4.35, 1.75
        g = graph(c, (x, y, x + side, y + side), (0, 1), (0, 1), [], [], over=0)
        rect(c, x, y, x + side, y + side, colour="light", width=0.6)
        c.path([g(0, 0), g(1, 1)], color="muted", width=0.7)
        curve(c, g, width=1.4)
        frame(c, g, OUR, width=1.3)
        c.path([g(*OUR.meet), g(0.36, OUR.top(0.36))], color="#465B73", width=0.8, dash="dotted")
        c.path([g(*OUR.meet), g(0.56, OUR.low(0.56))], color="#9D174D", width=0.8, dash="dotted")
        stairs(c, g, col, width=1.0)
        p = col.floors[col.feed - 1]
        dot(c, g(*p), r=0.08)
        words(c, g(*p)[0] - 0.1, g(*p)[1] + 0.22, str(col.feed), pos="left")
        words(c, x + side / 2, y + side + 0.45, f"feed on stage {col.feed}: {name}")
        words(c, x + side / 2, y - 0.45, f"{col.n:.1f} stages")

"""M1, Chapter 3, fig:avg-curve. The measured curve of SRM 1475 as strips, with both averages of the certificate."""

from _m1_03 import FULL, GREY, LABEL, MASS, NUM, STRIPS, Graph, bold, figure, log_axis, mark, math, page, rect, say, says, tint

MN, MW = LABEL
TOP = max(STRIPS, key=lambda s: s[2] / (s[1] - s[0]))
assert round(TOP[3], -2) == 26_700


@figure("m1-03-curve-of-1475", size=(FULL, 3.05), aspect="auto", kind="graph",
        alt="Fifty-six strips over a logarithmic axis of the molar mass form a hill that leans. Its top is at 26,700 grams per mole. A blue line with a disc marks the number average at 18,310, left of the top, and an orange line with a diamond the mass average at "
            "53,070, right of the top.")
def curve(c):
    page(c, FULL, 3.05)
    g = Graph(c, (1.35, 1.1, 13.1, 6.6), (2.7, 6.0), (0, 5.6))
    log_axis(g, [0, 1, 2, 3, 4, 5])
    g.names(y=r"percent of the mass for each step of 0.05 in $\log M$")
    for a, b, w, _ in STRIPS:
        rect(c, g.x(a), g.r[1], g.x(b), g.y(5 * w / (b - a)), "#8A93A3", tint(GREY, 0.75), 0.6)
    g.rule(math.log10(TOP[3]), GREY, 5.0, "dashed", 0.9)
    for m, ink, kind in ((MN, NUM, "n"), (MW, MASS, "w")):
        x = math.log10(m)
        g.rule(x, ink, 5.25, width=2.0)
        mark(c, g.x(x), g.r[1], kind)
    say(c, g.x(math.log10(MN)) - 0.15, g.y(4.95), bold("number average"), pos="left", color=NUM)
    say(c, g.x(math.log10(MN)) - 0.15, g.y(4.5), f"{MN:,} g/mol", pos="left", color=NUM)
    say(c, g.x(math.log10(MW)) + 0.15, g.y(4.95), bold("mass average"), pos="right", color=MASS)
    say(c, g.x(math.log10(MW)) + 0.15, g.y(4.5), f"{MW:,} g/mol", pos="right", color=MASS)
    says(c, 13.1, 6.9, "measured")

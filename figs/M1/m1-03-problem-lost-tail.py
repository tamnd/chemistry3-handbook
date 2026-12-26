"""M1, Chapter 3, fig:avg-problem-lost-tail. The curve of SRM 1475, and the same curve without the chains above 145,000 g/mol."""

from _m1_03 import FULL, GREY, MASS, STRIPS, WRONG, Graph, bold, figure, log_axis, page, rect, say, says, tint

CUT = 5.161
assert round(100 * sum(s[2] for s in STRIPS if s[0] >= CUT - 1e-9), 1) == 6.3 and round(10 ** CUT, -3) == 145_000


@figure("m1-03-problem-lost-tail", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="The hill of the measured curve on a logarithmic axis of the molar mass. The part to the right of 145,000 grams per mole is white with a dashed outline: these chains stayed in the filter. They are 6.3 percent of the mass.")
def tail(c):
    page(c, FULL, 2.65)
    g = Graph(c, (0.5, 1.1, 13.0, 6.0), (2.7, 6.0), (0, 5.5))
    for a, b, w, _ in STRIPS:
        gone = a >= CUT - 1e-9
        rect(c, g.x(a), g.r[1], g.x(b), g.y(5 * w / (b - a)), WRONG if gone else MASS, "white" if gone else tint(MASS, 0.75), 0.8, dash="dashed" if gone else "solid")
    log_axis(g, grid=False)
    g.names(y="share of the mass")
    g.rule(CUT, WRONG, 4.2, "dashed", 1.4)
    say(c, g.x(CUT) + 0.15, g.y(3.9), bold("stayed in the filter"), pos="right", color=WRONG)
    say(c, g.x(CUT) + 0.15, g.y(3.4), "6.3 percent of the mass", pos="right", color=WRONG)
    say(c, g.x(CUT) + 0.15, g.y(2.9), "above 145,000 g/mol", pos="right", color=GREY)
    says(c, 13.0, 6.3, "computed from the measured curve")

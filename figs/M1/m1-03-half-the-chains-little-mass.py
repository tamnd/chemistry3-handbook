"""M1, Chapter 3, fig:avg-half. The measured crowd once by mass and once by number, with one mark in both."""

from _m1_03 import FULL, GREY, INK, MASS, NUM, STRIPS, Graph, bold, figure, log_axis, page, say, says, tint

CUT = 4.014
CHAINS = sum(w / m for _, _, w, m in STRIPS)
BY_MASS = [(a, b, w) for a, b, w, _ in STRIPS]
BY_NUMBER = [(a, b, w / m / CHAINS) for a, b, w, m in STRIPS]
LEFT = [round(100 * sum(w for _, b, w in by if b <= CUT + 1e-9)) for by in (BY_MASS, BY_NUMBER)]
assert LEFT == [15, 52]


@figure("m1-03-half-the-chains-little-mass", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two hills over the same logarithmic axis of the molar mass. In the left one, counted by mass, the part to the left of the mark at 10,300 grams per mole is small, 15 percent. In the right one, counted by number, the hill has moved to the left, and the same "
            "part is 52 percent.")
def half(c):
    page(c, FULL, 2.8)
    for x0, by, ink, words, share in ((0.4, BY_MASS, MASS, "counted by mass", LEFT[0]), (7.3, BY_NUMBER, NUM, "counted by number", LEFT[1])):
        g = Graph(c, (x0, 1.1, x0 + 5.9, 5.7), (2.7, 6.0), (0, 5.6))
        for a, b, w in by:
            on = b <= CUT + 1e-9
            c.polygon([(g.x(a), g.r[1]), (g.x(a), g.y(5 * w / (b - a))), (g.x(b), g.y(5 * w / (b - a))), (g.x(b), g.r[1])], color=ink, fill=tint(ink, 0.35 if on else 0.86), width=0.5)
        log_axis(g, name="molar mass in g/mol", grid=False)
        g.rule(CUT, INK, 5.5, "dashed", 1.3)
        say(c, x0, 6.55, bold(words), pos="right", color=ink)
        say(c, g.x(CUT) - 0.15, g.y(5.2), bold(f"{share} percent"), pos="left", color=ink)
        say(c, g.x(CUT) + 0.15, g.y(5.2), f"{100 - share} percent", pos="right", color=GREY)
    says(c, 13.2, 6.55, "computed")

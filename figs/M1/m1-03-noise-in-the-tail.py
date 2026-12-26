"""M1, Chapter 3, fig:avg-noise. The left foot of the hill, enlarged, with the chains that a baseline can swallow."""

from _m1_03 import FULL, GREY, MASS, NUM, ROWS, STRIPS, WRONG, Graph, bold, both, figure, hill, math, page, random, say, says, tint

EDGE = 3.243
FOOT = [s for s in STRIPS if s[1] <= EDGE + 1e-9]
REST = [s for s in STRIPS if s[0] >= EDGE - 1e-9]
assert round(100 * sum(s[2] for s in FOOT), 3) == 0.475 and [round(v, -2) for v in both(REST)] == [17_800, 50_200] and round(10 ** EDGE, -1) == 1750


@figure("m1-03-noise-in-the-tail", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The left foot of the hill, from 500 to 6000 grams per mole. The strips below 1750 are dark and low. A trembling line runs over them and into the baseline. Beside it is a small table: with the foot the averages are 16,800 and 50,000, without it "
            "17,800 and 50,200.")
def foot(c):
    page(c, FULL, 2.6)
    g = Graph(c, (0.4, 1.0, 8.6, 5.7), (2.7, 3.78), (-0.06, 1.55))
    for a, b, w, _ in STRIPS:
        if b <= 3.78:
            h = 5 * w / (b - a)
            on = b <= EDGE + 1e-9
            c.polygon([(g.x(a), g.y(0)), (g.x(a), g.y(h)), (g.x(b), g.y(h)), (g.x(b), g.y(0))], color=NUM if on else MASS, fill=tint(NUM if on else MASS, 0.35 if on else 0.85), width=0.7)
    c.segment((g.r[0], g.y(0)), (g.r[2], g.y(0)), color=GREY, width=1.1)
    dice, line = random.Random(5), []
    f = [((a + b) / 2, 5 * w / (b - a)) for a, b, w, _ in STRIPS]
    for k in range(215):
        x = 2.7 + 0.005 * k
        y = 0.0
        for (p, q), (r, s) in zip(f, f[1:], strict=False):
            if p <= x <= r:
                y = q + (s - q) * (x - p) / (r - p)
        line.append((x, y + dice.uniform(-0.035, 0.035)))
    g.line(line, "ink", 0.9)
    for m in (500, 1000, 1750, 3000, 5000):
        v = math.log10(m)
        if v >= 2.7:
            c.segment((g.x(v), g.y(0) - 0.08), (g.x(v), g.y(0)), color=GREY, width=1.0)
        say(c, max(g.x(v), 0.7), g.y(0) - 0.36, f"{m:,}" if m > 5000 else str(m), color=GREY)
    say(c, 8.6, 0.35, "molar mass in g/mol, logarithmic", pos="left", color=GREY)
    g.rule(EDGE, WRONG, 0.95, "dashed", 1.3)
    say(c, g.x(EDGE) - 0.15, g.y(0.85), bold("0.475 percent of the mass"), pos="left", color=NUM)
    x = 9.1
    for y, words, v in ((5.3, "with the foot", both(STRIPS)), (2.9, "without the foot", both(REST))):
        say(c, x, y, bold(words), pos="right")
        say(c, x, y - 0.55, f"number average  {round(v[0], -2):,.0f}", pos="right", color=NUM)
        say(c, x, y - 1.05, f"mass average  {round(v[1], -2):,.0f}", pos="right", color=MASS)
    says(c, 13.3, 0.35, "computed")
    assert hill and ROWS

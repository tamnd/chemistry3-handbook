"""M1, Chapter 3, fig:avg-problem-column. The recorder trace of SRM 1475 on two Mondays, the second one late by 0.2 counts."""

from _m1_03 import FULL, GREY, MASS, NUM, Graph, bold, figure, mass_at, math, page, say, says, soft_hill

LATE = 0.2
HILL = soft_hill()


def height(v):
    """The signal at the count v: the share of the mass for each count."""
    x = math.log10(mass_at(v))
    for (a, p), (b, q) in zip(HILL, HILL[1:], strict=False):
        if a <= x <= b:
            return (p + (q - p) * (x - a) / (b - a)) * (0.0102 * v - 0.106)
    return 0.0


@figure("m1-03-problem-check-a-column", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two hills of the same form against the counts from 31 to 43, nearly on top of each other. The dashed one of this Monday lies to the right of the solid one by 0.2 counts. A small box enlarges one place of the slope and shows the step of 0.2.")
def mondays(c):
    page(c, FULL, 2.75)
    g = Graph(c, (0.5, 1.05, 9.2, 6.1), (30, 43), (0, 1.4))
    old = [(30 + k / 20, height(30 + k / 20)) for k in range(261)]
    new = [(v, height(v - LATE)) for v, _ in old]
    g.line(old, NUM, 1.7)
    g.line(new, MASS, 1.7, "dashed")
    g.frame((), range(30, 44, 1))
    g.names("counts", "signal of the detector")
    x0, x1, h0, h1 = 34.6, 35.6, 0.55, 1.05
    h = Graph(c, (10.0, 2.55, 13.2, 6.1), (x0, x1), (h0, h1))
    c.path([(g.x(a), g.y(b)) for a, b in ((x0, h0), (x1, h0), (x1, h1), (x0, h1), (x0, h0))], color=GREY, width=0.9)
    for pts, ink, dash in ((old, NUM, "solid"), (new, MASS, "dashed")):
        part = [p for p in pts if x0 - 1e-9 <= p[0] <= x1 + 1e-9 and h0 <= p[1] <= h1]
        h.line(part, ink, 1.9, dash)
    c.path([(10.0, 2.55), (13.2, 2.55), (13.2, 6.1), (10.0, 6.1), (10.0, 2.55)], color=GREY, width=0.9)
    level = 0.8
    a = next(v for v, y in ((34.6 + k / 1000, height(34.6 + k / 1000)) for k in range(1001)) if y >= level)
    c.segment((h.x(a), h.y(level)), (h.x(a + LATE), h.y(level)), color=GREY, width=1.4)
    say(c, h.x(a + LATE) + 0.12, h.y(level) - 0.3, "0.2 counts", pos="right", color=GREY)
    for y, ink, dash, words in ((1.75, NUM, "solid", "a year of Mondays"), (1.2, MASS, "dashed", "this Monday")):
        c.segment((10.0, y), (10.7, y), color=ink, width=1.8, dash=dash)
        say(c, 10.85, y, words, pos="right", color=ink)
    says(c, 13.2, 0.35, "computed")
    assert bold

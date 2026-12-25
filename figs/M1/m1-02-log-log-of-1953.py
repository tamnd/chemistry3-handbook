"""M1, Chapter 2, fig:gnt-log-log. The eight samples on two logarithmic axes."""

from _m1_02 import CHAIN, FULL, LONG, ODD, SMALL, Graph, bold, dot, figure, logs, math, page, say, says

P = [(math.log10(r[1]), math.log10(r[2])) for r in LONG if r is not ODD]
MX, MY = sum(p[0] for p in P) / 7, sum(p[1] for p in P) / 7
A = sum((x - MX) * (y - MY) for x, y in P) / sum((x - MX) ** 2 for x, _ in P)
assert round(A, 2) == 1.01


@figure("m1-02-log-log-of-1953", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="A graph with two logarithmic axes: the limiting viscosity number from 30 to 1000 millilitres per gram against the number of units from 50 to 1000. Seven full points lie along a straight line with the slope 1.01. An open point at 145 units lies "
            "below it.")
def loglog(c):
    page(c, FULL, 2.95)
    g = Graph(c, (1.3, 1.05, 13.1, 6.6), (1.699, 3), (1.477, 3))
    logs(g, "y", {2: "100", 3: "1000"})
    logs(g, "x", {2: "100", 3: "1000"})
    for v in (200, 500):
        say(c, g.x(math.log10(v)), 0.72, str(v), color="#6B7280")
        say(c, 1.15, g.y(math.log10(v)), str(v), pos="left", color="#6B7280")
    say(c, 1.15, g.y(math.log10(50)), "50", pos="left", color="#6B7280")
    g.names("number of units $x$, logarithmic", "limiting viscosity number in mL/g, logarithmic")
    g.line([(x, MY + A * (x - MX)) for x in (1.75, 3)], CHAIN, 1.5)
    for r in LONG:
        dot(c, g.x(math.log10(r[1])), g.y(math.log10(r[2])), 0.12, SMALL if r is ODD else CHAIN, r is not ODD, 1.8)
    say(c, g.x(2.62), g.y(2.62), bold("slope 1.01"), pos="left", color=CHAIN, size="small")
    say(c, g.x(math.log10(145)) + 0.3, g.y(math.log10(62)), bold("left out: 145 units"), pos="right", color=SMALL)
    says(c, 13.1, 6.95, "measured")

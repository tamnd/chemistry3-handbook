"""M1, Chapter 2, fig:gnt-trumpet. The molar mass that comes out of a titration whose volume is wrong by 0.03 mL."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, Graph, bold, figure, logs, math, page, say, says, tint

SLIP = 0.03


def volume(m):
    """The millilitres of a base with 0.10 mol/L for the ends in one gram."""
    return 10_000 / m


assert round(volume(5000), 2) == 2.0 and round(10_000 / (volume(100_000) + SLIP)) == 76923 and round(10_000 / (volume(100_000) - SLIP)) == 142857


@figure("m1-02-limit-of-the-titration", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A graph with two logarithmic axes: the reported molar mass against the true one, from 1000 to 300,000 grams per mole. A straight blue line lies in an orange band. The band is as thin as the line up to 10,000 and then opens like a trumpet: "
            "at 100,000 it goes from 77,000 to 143,000.")
def trumpet(c):
    page(c, FULL, 2.85)
    g = Graph(c, (1.75, 1.05, 13.1, 6.4), (3, 5.4), (3, 6))
    xs = [3 + 0.02 * k for k in range(121)]
    up = [(x, math.log10(10_000 / (volume(10 ** x) - SLIP))) for x in xs if volume(10 ** x) - SLIP > 0.0101]
    down = [(x, math.log10(10_000 / (volume(10 ** x) + SLIP))) for x in xs]
    c.polygon([*g.at(up), (g.x(up[-1][0]), g.r[3]), (g.x(5.4), g.r[3]), *g.at(down[::-1])] if up[-1][1] > 5.9 else [*g.at(up), *g.at(down[::-1])], color=None, fill=tint(SMALL, 0.7), width=0)
    g.line(up, SMALL, 1.0)
    g.line(down, SMALL, 1.0)
    logs(g, "y", {3: "1000", 4: "10,000", 5: "100,000", 6: "1,000,000"})
    logs(g, "x", {3: "1000", 4: "10,000", 5: "100,000"})
    g.names("true molar mass in g/mol", "reported molar mass in g/mol")
    g.line([(3, 3), (5.4, 5.4)], CHAIN, 1.8)
    say(c, g.x(3.25), g.y(4.75), bold("too little base read"), pos="right", color=SMALL)
    c.segment((g.x(4.12), g.y(4.75)), (g.x(4.96), g.y(5.08)), color=GREY, width=0.7)
    say(c, g.x(5.38), g.y(3.75), bold("too much base read"), pos="left", color=SMALL)
    c.segment((g.x(5.08), g.y(3.9)), (g.x(5.08), g.y(4.87)), color=GREY, width=0.7)
    says(c, 13.1, 6.8, "computed")

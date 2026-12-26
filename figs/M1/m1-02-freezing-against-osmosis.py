"""M1, Chapter 2, fig:gnt-freezing. The fall of the freezing point and the height of the column, each divided by the step that one can read."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, Graph, bold, figure, height, logs, math, page, rect, say, says


def ice(m):
    """The fall of the freezing point of 10 g in 1 kg of water, in steps of 0.001 K."""
    return 1.86 * 10 / m / 0.001


def tube(m):
    """The height of the column in steps of 1 mm."""
    return height(10, m) / 0.001


assert round(ice(342.3)) == 54 and round(ice(22_800), 1) == 0.8 and round(tube(22_800)) == 111 and round(tube(225_000)) == 11


@figure("m1-02-freezing-against-osmosis", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with two logarithmic axes: the signal in readable steps against the molar mass. Two parallel lines fall. The upper one, the osmotic pressure, stays above 1 up to a million grams per mole. The lower one, the freezing point, "
            "goes under 1 at 19,000 grams per mole. The field below 1 is grey.")
def signals(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.5, 1.05, 13.1, 6.75), (2, 6), (-2, 4.5))
    rect(c, g.r[0], g.r[1], g.r[2], g.y(0), None, "#ECEEF1", 0)
    logs(g, "y", {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10,000"})
    logs(g, "x", {2: "100", 3: "1000", 4: "10,000", 5: "100,000", 6: "1,000,000"})
    g.names("molar mass in g/mol", "signal, in steps that one can read")
    for f, ink in ((tube, CHAIN), (ice, SMALL)):
        g.line([(2, math.log10(f(100))), (6, math.log10(f(1e6)))], ink, 1.8)
    c.segment((g.r[0], g.y(0)), (g.r[2], g.y(0)), color=GREY, width=1.2, dash="dashed")
    say(c, g.x(4.15), g.y(2.95), [bold("osmotic pressure"), "a ruler with 1 mm"], pos="right", color=CHAIN)
    say(c, g.x(2.12), g.y(0.95), [bold("freezing point"), "a thermometer with 0.001 K"], pos="right", color=SMALL)
    say(c, 1.75, 1.45, "nothing to see down here", pos="right", color=GREY)
    says(c, 13.1, 7.05, "computed")

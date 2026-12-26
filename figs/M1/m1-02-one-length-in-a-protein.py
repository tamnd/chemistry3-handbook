"""M1, Chapter 2, fig:gnt-one-length. A single line for a protein and a hill for a polymer that people have made."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, Graph, bold, figure, logs, math, page, say


@figure("m1-02-one-length-in-a-protein", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A graph of the number of molecules against the molar mass on a logarithmic axis from 1000 to 1,000,000. A blue line stands at 68,000 grams per mole, haemoglobin. An orange hill, a polymer made by people, reaches from 2000 to 500,000.")
def one(c):
    page(c, FULL, 2.4)
    g = Graph(c, (0.5, 1.05, 13.1, 5.3), (3, 6), (0, 1.1))
    g.area([(3 + 0.03 * k, 0.55 * math.exp(-((3 + 0.03 * k - 4.4) / 0.42) ** 2)) for k in range(101)], SMALL, 0.8, 1.3)
    logs(g, "x", {3: "1000", 4: "10,000", 5: "100,000", 6: "1,000,000"})
    g.names("molar mass in g/mol", "how many")
    g.rule(math.log10(68_000), CHAIN, 1.0, width=3.0)
    say(c, g.x(math.log10(68_000)) + 0.25, 4.75, [bold("haemoglobin"), "all molecules alike"], pos="right", color=CHAIN)
    say(c, g.x(4.4), g.y(0.3), [bold("a polymer"), "made by people"], color=SMALL)
    assert GREY

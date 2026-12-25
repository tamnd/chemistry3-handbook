"""P7, Chapter 13, fig:pwr-one-cell-two-curves. The voltage of a cell as the distance between two measured curves."""

from _p7_13 import CARBON, HOSTS, MARK, OXIDE, graph, page, say, volts

from chb.figlib import FULL, figure

GAPS = [(x, volts("graphite", x), volts("NMC111", 1 - x)) for x in (0.1, 0.5, 0.9)]
assert [f"{b - a:.2f}" for _, a, b in GAPS] == ["3.46", "3.70", "4.09"]


@figure("p7-13-one-cell-two-curves", size=(FULL, 3.0), kind="graph",
        alt="Voltage against lithium metal from 0 to 4.5 volts, against the share of the graphite that is full. The curve of the oxide climbs from 3.6 to 4.2 while the graphite fills. The curve of graphite lies below 0.3 and sinks nearly to zero. "
            "Three double arrows between them: 3.46 volts at 0.1, 3.70 at 0.5 and 4.09 at 0.9.")
def two(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 1), (0, 4.6), (1.3, 1.25, 10.6, 6.8), (0, 0.2, 0.4, 0.6, 0.8, 1), range(5), "share of the graphite that is full", "voltage against lithium metal, V", xl=["0", "0.2", "0.4", "0.6", "0.8", "1"])
    c.curve([f(1 - x, u) for x, u in HOSTS["NMC111", "in"] if u <= 4.6], color=OXIDE, width=1.8)
    c.curve([f(x, u) for x, u in HOSTS["graphite", "in"] if u <= 1.0], color=CARBON, width=1.8)
    for x, a, b in GAPS:
        c.arrow(f(x, a + 0.03), f(x, b - 0.03), color="accent", width=1.2, both=True, layer=MARK)
        say(c, f(x, 2.45), f"{b - a:.2f} V", gap=4)
    say(c, (10.75, f(0, 4.2)[1]), "oxide, empties", gap=0, color=OXIDE)
    say(c, (10.75, f(0, 0.25)[1]), "graphite, fills", gap=0, color=CARBON)

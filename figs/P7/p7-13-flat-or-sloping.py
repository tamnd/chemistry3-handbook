"""P7, Chapter 13, fig:pwr-flat-or-sloping. Three hosts that fill, against lithium metal. Data: Flores and others, 2026, CC BY 4.0."""

from _p7_13 import CARBON, HOSTS, OXIDE, graph, page, say, volts

from chb.figlib import FULL, figure

IRON = "#C2410C"
assert round(1000 * (volts("LFP", 0.05) - volts("LFP", 0.9))) in range(10, 19) and round(volts("NMC111", 0.2) - volts("NMC111", 0.8), 2) == 0.33


@figure("p7-13-flat-or-sloping", size=(FULL, 3.4), kind="graph",
        alt="Voltage against lithium metal and the share of charge, two graphs. Above, from 3 to 4.4 volts: iron phosphate is level at 3.4 from nearly empty to nearly full, and the oxide slopes from 4.3 to 3.6 without a step, and then both plunge. Below, from 0 to 0.4 volts: "
            "graphite falls steeply to 0.2 and then goes down in level parts with small steps near 0.2, 0.11 and 0.07.")
def hosts(c):
    page(c, FULL, 3.4)
    f = graph(c, (0, 1), (3.0, 4.4), (1.4, 4.0, 9.8, 7.8), (0, 0.2, 0.4, 0.6, 0.8, 1), (3.0, 3.5, 4.0), "", "voltage against lithium metal, V", xl=[""] * 6, yl=["3.0", "3.5", "4.0"])
    g = graph(c, (0, 1), (0, 0.4), (1.4, 1.15, 9.8, 3.55), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4), "share of the charge that went in", "", xl=["0", "0.2", "0.4", "0.6", "0.8", "1"], yl=["0", "0.2", "0.4"])
    for host, colour, frame, low, high in (("LFP", IRON, f, 3.0, 4.4), ("NMC111", OXIDE, f, 3.0, 4.4), ("graphite", CARBON, g, 0, 0.4)):
        c.curve([frame(x, u) for x, u in HOSTS[host, "in"] if low <= u <= high], color=colour, width=1.7)
    say(c, (10.0, f(0, 3.72)[1]), "oxide (NMC),", gap=0, color=OXIDE)
    say(c, (10.0, f(0, 3.72)[1] - 0.45), "sloping", gap=0, color=OXIDE)
    say(c, (10.0, f(0, 3.33)[1]), "iron phosphate,", gap=0, color=IRON)
    say(c, (10.0, f(0, 3.33)[1] - 0.45), "flat", gap=0, color=IRON)
    say(c, (10.0, g(0, 0.14)[1]), "graphite,", gap=0, color=CARBON)
    say(c, (10.0, g(0, 0.14)[1] - 0.45), "small steps", gap=0, color=CARBON)

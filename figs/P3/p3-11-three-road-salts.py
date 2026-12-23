"""P3, Chapter 11, fig:osm-three-salts. The curves of ice with four salts, each to its lowest point."""

from _p3_11 import BRINE, CHLORIDE, HYDRATE, LOWERINGS, SUGAR, dot, draw, freezes, graph, page, percent, words

from chb.figlib import FULL, figure


@figure("p3-11-three-road-salts", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Temperature of the first ice against percent of salt for four salts. Epsom salt ends at minus 3.9 degrees and 16.5 percent, table salt at minus 21.1 degrees and 23.3 percent, magnesium chloride at minus 33.5 degrees and 21.9 percent, calcium chloride at minus 51 degrees and 32.4 percent.")
def salts(c):
    page(c, FULL, 3.4)
    f = graph(c, (0, 35), (-55, 5), (1.4, 1.25, 12.9, 7.65), [0, 5, 10, 15, 20, 25, 30, 35], [-50, -40, -30, -20, -10, 0], "percent of the salt without its crystal water", "°C", left=0.7)
    ends = {}
    for s, col, name, dx, dy, pos in (("MgSO4", CHLORIDE, "Epsom salt: −3.9 °C", 0.6, 0.3, "right"), ("NaCl", BRINE, "table salt: −21.1 °C", 0.6, 0.3, "right"),
                                      ("MgCl2", SUGAR, "magnesium chloride: −33.5 °C", -1.0, -1.5, "left"), ("CaCl2", HYDRATE, "calcium chloride: −51 °C", -1.0, 0, "left")):
        w = percent(LOWERINGS[s][-1][0], s)
        draw(c, f, [(0, 0)] + [(w * k / 90, freezes(w * k / 90, s)) for k in range(1, 90)] + [(w, -LOWERINGS[s][-1][0] * LOWERINGS[s][-1][1])], col, 2.0)
        m, q = LOWERINGS[s][-1]
        ends[s] = (round(w, 1), round(m * q, 1))
        dot(c, f(w, -m * q), col, 0.1)
        words(c, *f(w + dx, -m * q + dy), name, col, pos=pos)
    assert ends["NaCl"] == (23.3, 21.1) and ends["MgSO4"][1] == 3.9 and ends["MgCl2"][1] == 33.5 and round(ends["CaCl2"][1]) == 51, ends

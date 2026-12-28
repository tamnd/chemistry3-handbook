"""Q2, Chapter 7, fig:cnf-one-start. One hundred starts of alanine by chance and the valley of MMFF94 in which each one ended. Data: data/Q2/alanine-shapes, starts.csv."""
from collections import Counter

from _q2_07 import CHEAP, FIELD, FULL, GREY, INK, computed, dashes, data, figure, graph, lines, page, spread, words


@figure("q2-07-one-start-one-shape", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A graph with the number of the start from 1 to 100 to the right and the energy of the valley from 0 to 30 kJ/mol upwards. One hundred circles lie on six lines between 16.7 and 27.0 kJ/mol. The lines carry 24, 24, 24, 14, 8 and 6 circles. Two dashed lines near 0 kJ/mol have no circle.")
def starts(c):
    page(c, FULL, 3.4)
    f = graph(c, (1.0, 1.15, 10.3, 7.75), (0, 101), (-1, 30), range(0, 101, 20), range(0, 31, 5), "number of the start", "energy by MMFF94, kJ/mol")
    got = [(int(r["start"]), int(r["end"]), float(r["MMFF94_kJ_mol"])) for r in data("alanine-shapes", "starts") if r["kind"] == "chance"]
    n = Counter(e for _, e, _ in got)
    assert sorted(n.values()) == [6, 8, 14, 24, 24, 24]
    shapes = sorted(n)
    at = spread([f(0, CHEAP[s][0])[1] for s in shapes], 0.42)
    for s, y in zip(shapes, at):
        h = f(101, CHEAP[s][0])
        c.segment(f(0, CHEAP[s][0]), h, color="#D1D5DB", width=0.7)
        c.segment(h, (10.65, y), color=GREY, width=0.6)
        words(c, 10.75, y, f"shape {s}: {n[s]}", pos="right", gap=0, color=INK)
    words(c, 10.75, 7.95, "starts in it", pos="right", gap=0, color=GREY)
    computed(c, [f(i, e) for i, _, e in got], color=FIELD, r=0.062)
    for s in (1, 2):
        dashes(c, f(0, CHEAP[s][0]), f(101, CHEAP[s][0]), color=INK)
    lines(c, 10.75, f(0, 0.9)[1], "shapes 1 and 2:", "no start", pos="right", gap=0)

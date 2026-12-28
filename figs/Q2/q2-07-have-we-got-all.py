"""Q2, Chapter 7, fig:cnf-got-all. The number of different valleys of alanine after each try. Data: data/Q2/alanine-shapes, starts.csv."""
from _q2_07 import FIELD, FULL, HYBRID, data, figure, graph, lines, page


@figure("q2-07-have-we-got-all", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with the number of tries from 0 to 100 to the right and the number of different shapes from 0 to 12 upwards. The line of the list by rule climbs in steps to 11 at try 31 and ends at try 36. The line of the list by chance climbs to 5 at try 11 and to 6 at try 42, and then it stays flat up to try 100.")
def got(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.0, 1.15, 12.6, 6.7), (0, 100), (0, 12), range(0, 101, 10), range(0, 13, 2), "number of tries", "different shapes found")
    last = {}
    for kind, col in (("rule", HYBRID), ("chance", FIELD)):
        seen, path = set(), [f(0, 0)]
        for r in sorted((r for r in data("alanine-shapes", "starts") if r["kind"] == kind), key=lambda r: int(r["start"])):
            k = int(r["start"])
            path.append(f(k, len(seen)))
            seen.add(r["end"])
            path.append(f(k, len(seen)))
        c.path(path, color=col, width=2.0)
        last[kind] = (k, len(seen))
    assert last == {"rule": (36, 11), "chance": (100, 6)}, last
    lines(c, *f(38, 11), "36 starts by rule: 11 shapes", pos="right", gap=0, color=HYBRID)
    lines(c, *f(62, 6.8), "100 starts by chance: 6 shapes", pos="right", gap=0, color=FIELD)

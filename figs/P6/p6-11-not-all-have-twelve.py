"""P6, Chapter 11, fig:rdf-not-all. The neighbours of each of 500 atoms at one moment (simulated)."""

from _p6_11 import ATOMS, FACTOR, NARROW, SIDE, graph, page, rect, words

from chb.figlib import figure


@figure("p6-11-not-all-have-twelve", size=(NARROW, 2.5), kind="graph",
        alt="Eight columns for 9 to 16 neighbours. Their heights are 5, 28, 84, 157, 149, 57, 18 and 2 atoms. The highest is "
            "at 12.")
def fig(c):
    page(c, NARROW, 2.5)
    p, side = ATOMS["liquid-100"], SIDE["liquid-100"]
    n = [sum(sum((u - v - side * round((u - v) / side)) ** 2 for u, v in zip(a, b)) < 0.535**2 for b in p) - 1 for a in p]
    count = {k: n.count(k) for k in range(min(n), max(n) + 1)}
    assert count == {9: 5, 10: 28, 11: 84, 12: 157, 13: 149, 14: 57, 15: 18, 16: 2}
    f = graph(c, (1.4, 1.35, 11.6, 5.4), (8.3, 16.7), (0, 180), range(9, 17), (0, 50, 100, 150), "neighbours of the atom", "atoms")
    for k, v in count.items():
        (x0, y0), (x1, y1) = f(k - 0.38, 0), f(k + 0.38, v)
        rect(c, x0, y0, x1, y1, color=FACTOR, fill=FACTOR, k=0.65, width=0.9)
        words(c, (x0 + x1) / 2, y1 + 0.24, str(v))

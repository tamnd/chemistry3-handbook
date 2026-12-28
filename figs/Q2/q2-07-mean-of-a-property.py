"""Q2, Chapter 7, fig:cnf-mean-length. The length and the energy of each shape of pentane; the area of a circle is the share of all copies at 298.15 K. Data: data/Q2/butane-turn, chains.csv and reference.csv."""
from _q2_07 import EXACT, FULL, GREY, data, dist, figure, graph, of_collection, page, shares, sqrt, tint, words

SHAPES = (("P_TT", "aa", 1), ("P_TG", "a+", 4), ("P_GG", "++", 2), ("P_GX", "+−", 4))


def length(shape):
    """From one end carbon to the other, in angstroms: the ends are the two carbon atoms with one carbon beside them."""
    p = [q for a, q in of_collection(shape) if a == "C"]
    ends = [q for q in p if sum(0 < dist(q, r) < 1.7 for r in p) == 1]
    return dist(*ends)


@figure("q2-07-mean-of-a-property", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph with the energy of the four shapes of pentane to the right and the length of the chain upwards. The shape aa at zero energy has 5.07 angstroms and a large circle. The shape a+ at 2.6 kJ/mol has 4.54 and the largest circle. The shape ++ at 4.0 has 3.67 and a smaller one, and +− at 11.8 has 3.39 and a very small one. A dashed red line marks the mean of 4.59.")
def mean(c):
    page(c, FULL, 3.2)
    gap = {r["shape"]: 4.184 * float(r["gap_kcal_mol"]) for r in data("butane-turn", "reference")}
    e = [gap.get(s, 0.0) for s, _, _ in SHAPES]
    w = shares([(g, v) for (_, _, g), v in zip(SHAPES, e)])
    y = [length(s) for s, _, _ in SHAPES]
    assert [round(v, 2) for v in y] == [5.07, 4.54, 3.67, 3.39] and [round(100 * v, 1) for v in w] == [35.1, 49.8, 13.9, 1.2], (y, w)
    m = sum(a * b for a, b in zip(w, y))
    f = graph(c, (1.0, 1.15, 12.9, 7.1), (-1.5, 14), (3, 5.6), range(0, 14, 2), (3, 3.5, 4, 4.5, 5, 5.5), "energy, kJ/mol", "length, Å")
    for a, x, z, (_, name, _) in zip(w, e, y, SHAPES):
        r = 1.05 * sqrt(a)
        c.circle(f(x, z), r, color=GREY, fill=tint(GREY, 0.75), width=1.0)
        q = f(x, z)
        words(c, q[0] + r + 0.12, q[1] + (-0.42 if name == "a+" else 0), f"{name}, {100 * a:.0f} \\%", pos="right", gap=0)
    c.segment(f(-1.5, m), f(14, m), color=EXACT, width=1.3, dash="dashed")
    words(c, *f(13.8, m + 0.13), f"mean: {m:.2f} Å", pos="left", gap=0, color=EXACT)

"""Q2, Chapter 3, fig:bas-with-without. The pair of waters by MP2 in eight sets, with and without borrowed functions. Data: data/Q2/two-waters, pull.csv."""
from _q2_03 import BAD, FULL, GOOD, SET, STRUT, by_others, computed, figure, frame, math, page, table

REFERENCE = -20.87              # 4.989 kcal/mol


def pulls(method="MP2"):
    return sorted(((int(r["functions"]), r["set"], float(r["plain_kJ_mol"]), float(r["borrowed_kJ_mol"])) for r in table("two-waters", "pull") if r["method"] == method), key=lambda r: r[0])


@figure("q2-03-binding-with-and-without", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph with the number of functions of a pair of water molecules from 36 to 230 to the right and the energy of the pair upwards, in kilojoules per mole, all below zero. The points of the plain difference lie below, the points with the loan taken off above. The two rows come closer to each other to the right.")
def pull(c):
    page(c, FULL, 3.1)
    data = pulls()
    low = 5 * math.floor(min(r[2] for r in data) / 5)
    f = frame(c, (math.log2(33), math.log2(260)), (low, -10), (1.3, 1.1, 12.9, 7.2))
    f.axes("", "", grid=True, xticks=[math.log2(k) for k in (50, 100, 200)], xticklabels=["50", "100", "200"], yticks=list(range(low, -9, 5)), yticklabels=[f"−{-v}" for v in range(low, -9, 5)])
    c.segment(f(math.log2(33), REFERENCE), f(math.log2(260), REFERENCE), color="muted", width=1.0, dash="dashed")
    by_others(c, f(math.log2(250), REFERENCE), "#111827")
    for i, colour in ((2, BAD), (3, GOOD)):
        for r in data:
            computed(c, f(math.log2(r[0]), r[i]), colour, r=2.7)
    for r in data:
        c.segment(f(math.log2(r[0]), r[2] + 0.25), f(math.log2(r[0]), r[3] - 0.25), color="muted", width=0.7)
        c.text(f(math.log2(r[0]), r[2]), STRUT + SET[r[1]], pos="below", gap=4, size="small")
    c.text((0.05, 7.55), STRUT + "energy of the pair, kJ/mol", pos="right", gap=0)
    c.text((7.1, 0.25), STRUT + "number of functions for the pair")

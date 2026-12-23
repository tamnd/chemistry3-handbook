"""Q1, Chapter 10, fig:ion-check-map. Three maps with the same lines and without names."""

from _q1_10 import BEST, FULL, ION, LEVELS, cloud_map, cut, figure, page, proton, text

H = 2.1
K = 0.46
assert cut(ION.cloud("half", BEST), 0) < LEVELS[3] < cut(ION.cloud("sum", BEST), 0)      # one line tells the two apart


@figure("q1-10-check-map", size=(FULL, H), kind="graph",
        alt="Three maps, a, b and c, each with two protons. In a, every line is a loop round one proton. In b, the outer lines go round both protons and three pairs of lines are separate rings. In c, one line more goes round both protons and it is only a little narrower in the middle.")
def three(c):
    page(c, FULL, H)
    for x, name, kind in ((2.25, "a", "difference"), (6.73, "b", "half"), (11.2, "c", "sum")):
        cloud_map(c, (x, 2.9), K, ION.cloud(kind, BEST), levels=LEVELS[:7], box=(-4.7, 4.7, -3.8, 3.8), width=0.8)
        for s in (-1, 1):
            proton(c, x + s * K * BEST / 2, 2.9, 0.08)
        text(c, x, 0.5, f"({name})", size="small")

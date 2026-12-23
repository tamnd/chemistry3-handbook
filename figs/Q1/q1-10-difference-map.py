"""Q1, Chapter 10, fig:ion-difference-map. The sum minus half of each atom at 131.9 pm: where there is more and where there is less."""

from _q1_10 import BEST, FULL, GREY, ION, SQUARE, cloud_map, figure, page, proton, text

H = 2.9
K = 1.15
NEW, OLD = ION.cloud("sum", BEST), ION.cloud("half", BEST)
assert round(ION.moved(NEW, OLD), 3) == 0.076


@figure("q1-10-difference-map", size=(FULL, H), kind="graph",
        alt="A map with full purple lines in the space between the two protons, where the density has grown, and dashed grey lines round and behind each proton, where it has fallen. The dashed lines are closest together at the protons.")
def moved(c):
    page(c, FULL, H)
    x, y = 6.73, 3.75
    steps = [0.032 / 2**k for k in range(6)]
    cloud_map(c, (x, y), K, lambda z, r: OLD(z, r) - NEW(z, r), levels=steps, color=GREY, dash="dashed", box=(-5.2, 5.2, -3.4, 3.4), n=200, width=0.8)
    cloud_map(c, (x, y), K, lambda z, r: NEW(z, r) - OLD(z, r), levels=steps, color=SQUARE, box=(-5.2, 5.2, -3.4, 3.4), n=200)
    for s, n in ((-1, "A"), (1, "B")):
        proton(c, x + s * K * BEST / 2, y, 0.12)
        text(c, x + s * (K * BEST / 2 + 0.1), y - 0.08, n, pos="below", gap=2)
    text(c, x, y + 0.75, "more", SQUARE, size="small", halo=True)
    for s in (-1, 1):
        text(c, x + s * 3.0, y + 0.62, "less", "#4B5563", size="small", halo=True)
    text(c, 0.2, 0.75, "The outermost lines are at 0.001 electron per cubic bohr.", pos="right", gap=0)
    text(c, 0.2, 0.3, "Each line inside has twice the value of its neighbour.", pos="right", gap=0)

"""Q1, Chapter 10, fig:ion-missing. The exact cloud minus the cloud of the sum with its best size, at 2 bohr."""

from _q1_10 import FULL, GREY, ION, SQUARE, cloud_map, cut, figure, page, proton, text

H = 2.9
K = 1.2
NEW, OLD = ION.cloud("exact", 2.0), ION.cloud("size", 2.0)
assert cut(NEW, 0.5) > cut(OLD, 0.5) and cut(NEW, 1.0) < cut(OLD, 1.0) and cut(NEW, 1.4) < cut(OLD, 1.4)


@figure("q1-10-what-the-guess-misses", size=(FULL, H), kind="graph",
        alt="A map with two protons. Full purple lines fill the space between the protons, where the exact cloud has more. Dashed grey lines go round each proton and the space behind it, where it has less.")
def missing(c):
    page(c, FULL, H)
    x, y = 6.73, 3.85
    steps = [0.032 / 2**k for k in range(6)]
    box = (-5, 5, -3.2, 3.2)
    cloud_map(c, (x, y), K, lambda z, r: OLD(z, r) - NEW(z, r), levels=steps, color=GREY, dash="dashed", box=box, n=240, width=0.8)
    cloud_map(c, (x, y), K, lambda z, r: NEW(z, r) - OLD(z, r), levels=steps, color=SQUARE, box=box, n=240)
    for s, n in ((-1, "A"), (1, "B")):
        proton(c, x + s * K, y, 0.11)
        text(c, x + s * K, y - 0.1, n, pos="below", gap=2, halo=True)
    text(c, x, y + 0.6, "more", SQUARE, size="small", halo=True)
    for s in (-1, 1):
        text(c, x + s * 2.35, y, "less", "#4B5563", size="small", halo=True)
    text(c, 0.2, 0.7, "The outermost lines are at 0.001 electron per cubic bohr.", pos="right", gap=0)
    text(c, 0.2, 0.25, "Each line inside has twice the value of its neighbour.", pos="right", gap=0)

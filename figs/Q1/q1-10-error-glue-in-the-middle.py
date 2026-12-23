"""Q1, Chapter 10, fig:ion-error-glue. The idea of a point of glue, crossed out, beside the exact cloud."""

from _q1_10 import GREY, ION, KINETIC, NARROW, SQUARE, cloud_map, cross, figure, page, proton, text

H = 2.6
K = 0.78
D = ION.cloud("exact", 2.0)
SHARE = ION.held(D, -1.0, 1.0)
assert round(SHARE, 3) == 0.638


@figure("q1-10-error-glue-in-the-middle", size=(NARROW, H), kind="drawing",
        alt="Left, crossed out: two protons with one point of electron exactly halfway between them and two arrows from the protons to it. Right: the map of the exact cloud round both protons, with two dashed planes through the protons. 0.64 of the electron is between the planes and 0.18 is on each outer side.")
def glue(c):
    page(c, NARROW, H)
    y = 3.6
    cross(c, 0.6, 2.2, 4.8, 5.0)
    for s in (-1, 1):
        proton(c, 2.7 + 1.45 * s, y, 0.2)
        c.arrow((2.7 + 1.15 * s, y), (2.7 + 0.35 * s, y), color=GREY, width=1.0)
    c.circle((2.7, y), 0.13, n=30, color=None, fill=SQUARE)
    text(c, 2.7, 0.55, "a point of glue", KINETIC, size="small")
    x = 8.9
    cloud_map(c, (x, y), K, D, levels=[0.24 / 2**k for k in range(1, 7)], box=(-4.4, 4.4, -3.4, 3.4))
    for s in (-1, 1):
        c.segment((x + s * K, y - 2.35), (x + s * K, y + 2.35), color="#1F2328", width=0.8, dash="dashed")
        proton(c, x + s * K, y, 0.11)
        text(c, x + s * 2.35, y + 2.45, f"{(1 - SHARE) / 2:.2f}", SQUARE, gap=0, size="small")
    text(c, x, y + 2.45, f"{SHARE:.2f}", SQUARE, gap=0, size="small")
    text(c, x, 0.55, "exact: shares of the electron", size="small")

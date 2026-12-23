"""Q1, Chapter 13, fig:scf-build-the-fock-matrix. The Fock matrix of the first cloud of HeH+ as a sum of tables."""
from _q1_13 import CARD, FIRST, FULL, GAIN, KINETIC, POTENTIAL, SQUARE, TOTAL, fock, lines, page, square

from chb.figlib import figure


@figure("q1-13-build-the-fock-matrix", size=(FULL, 2.5), kind="drawing",
        alt="Four tables with two rows and two columns: F equals H plus the push of the cloud minus half of the exchange. H has minus 2.6527, minus 1.3472, minus 1.7318. The push has 2.5248, 0.8593 and 1.2378 on the first line and the corner. "
            "Half of the exchange has 1.2624, 0.4852 and 0.2489. F has minus 1.3903, minus 0.9731 and minus 0.7428. Under them the density table with 1.7269, 0.2596 and 0.0390, which makes both pushes.")
def tables(c):
    page(c, FULL, 2.5)
    v, p = CARD, FIRST
    J = [p[0] * v["11|11"] + 2 * p[1] * v["11|12"] + p[2] * v["11|22"], p[0] * v["11|12"] + 2 * p[1] * v["12|12"] + p[2] * v["22|12"],
         p[0] * v["11|22"] + 2 * p[1] * v["22|12"] + p[2] * v["22|22"]]
    X = [(p[0] * v["11|11"] + 2 * p[1] * v["11|12"] + p[2] * v["12|12"]) / 2, (p[0] * v["11|12"] + p[1] * (v["12|12"] + v["11|22"]) + p[2] * v["22|12"]) / 2,
         (p[0] * v["12|12"] + 2 * p[1] * v["22|12"] + p[2] * v["22|22"]) / 2]
    H = [v["H11"], v["H12"], v["H22"]]
    F = [h + j - x for h, j, x in zip(H, J, X, strict=True)]
    assert max(abs(a - b) for a, b in zip(F, fock(v, p), strict=True)) < 1e-9 and [round(a, 4) for a in F] == [-1.3903, -0.9731, -0.7428]
    x, w = [0.15, 3.65, 7.15, 10.65], 1.33
    for x0, a, colour, name in zip(x, (F, H, J, X), (TOTAL, POTENTIAL, KINETIC, GAIN), (r"\mathsf F", r"\mathsf H", r"\text{push}", r"\tfrac12\,\text{exchange}"), strict=True):
        square(c, x0, 5.2, [[a[0], a[1]], [a[1], a[2]]], title=name, w=w, h=0.72, color=colour)
    for x0, sign in zip(x[1:], ("=", "+", "{-}"), strict=True):
        c.label((x0 - 0.42, 4.48), sign, pos="center", size="normalsize")
    lines(c, 4.98, 3.35, "one electron", "and the nuclei", color="muted")
    # the density stands under the two tables that it makes
    square(c, 8.9, 1.75, [[p[0], p[1]], [p[1], p[2]]], w=w, h=0.72, color=SQUARE)
    c.label((8.55, 1.03), r"\mathsf P", pos="center")
    c.path([(9.5, 1.85), (8.5, 3.6)], width=1.1, arrow="->", color=SQUARE)
    c.path([(10.9, 1.85), (11.9, 3.6)], width=1.1, arrow="->", color=SQUARE)
    c.text((10.2, 2.75), "the cloud", color=SQUARE)

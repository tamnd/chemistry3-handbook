"""T2, Chapter 10, fig:abx-solvent-shapes. The structures of 2-aminoethanol and N-methyldiethanolamine."""

from _t2 import page, words
from _t2_10 import left, math

from chb.figlib import FULL, figure

BLUE, RED = "#1D4ED8", "#B91C1C"


def bond(c, p, q, a=0.0, b=0.0):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    c.segment((p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), color="ink", width=1.3)


@figure("t2-10-solvent-shapes", size=(FULL, 2.0), kind="structure",
        alt="Two structural formulas. On the left H2N, CH2, CH2, OH in a chain. On the right a nitrogen atom with a methyl group "
            "and with two chains of CH2, CH2, OH.")
def views(c):
    page(c, FULL, 2.0)
    u, v = 0.78, 0.45
    p = [(1.7 + i * u, 3.0 + (v if i % 2 else 0)) for i in range(4)]
    bond(c, p[0], p[1], a=0.28)
    bond(c, p[1], p[2])
    bond(c, p[2], p[3], b=0.28)
    c.text(p[0], r"$\mathrm{H_2N}$", pos="left", gap=-5, color=BLUE)
    c.text(p[3], r"$\mathrm{OH}$", pos="right", gap=-5, color=RED)
    n = (9.3, 3.0)
    c.text(n, r"$\mathrm{N}$", pos="center", color=BLUE)
    bond(c, n, (n[0], n[1] + 0.95), a=0.25)
    for s in (-1, 1):
        q = [(n[0] + s * i * u, n[1] - (v if i % 2 else 0)) for i in range(4)]
        bond(c, q[0], q[1], a=0.25)
        bond(c, q[1], q[2])
        bond(c, q[2], q[3], b=0.28)
        c.text(q[3], r"$\mathrm{HO}$" if s < 0 else r"$\mathrm{OH}$", pos="left" if s < 0 else "right", gap=-5, color=RED)
    words(c, 2.9, 1.5, ["MEA", "2-aminoethanol"])
    words(c, 9.3, 1.5, ["MDEA", "N-methyldiethanolamine"])

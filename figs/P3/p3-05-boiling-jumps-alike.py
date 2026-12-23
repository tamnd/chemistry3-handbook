"""P3, Chapter 5, fig:low-trouton. The entropy of boiling of twelve liquids."""

from _p3_05 import ENTROPY, MATTER, STOCK, dot, page, physics, rect, tint, words

from chb.figlib import FULL, figure

LIQUIDS = (("helium", 4.224, 0.0823), ("hydrogen", 20.369, 0.9045), ("nitrogen", 77.355, 5.580), ("oxygen", 90.188, 6.818), ("argon", 87.302, 6.437),
           ("methane", 111.671, 8.195), ("butadiene", 268.74, 22.477), ("hexane", 341.87, 28.881), ("benzene", 353.221, 30.753),
           ("ammonia", 239.829, 23.326), ("methanol", 337.636, 35.281), ("water", 373.126, 40.651))      # K, kJ/mol


@figure("p3-05-boiling-jumps-alike", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Twelve liquids, each with a dot for the entropy of boiling in J/(mol K). Helium 19 and hydrogen 44 are low. Nitrogen 72, methane and argon 73 to 74, oxygen 76, butadiene 84, hexane 84 and benzene 87 lie in a band. "
            "Ammonia 97, methanol 104 and water 109 are higher.")
def jumps(c):
    page(c, FULL, 3.4)
    f = physics.Frame(c, (0, 120), (-0.6, 11.6), box=(2.6, 1.1, 12.9, 8.3))
    rect(c, f(72, 0)[0], 1.1, f(87.1, 0)[0], 8.3, tint(ENTROPY, 0.86), None)
    f.axes("", "", "", "", xticks=(0, 20, 40, 60, 80, 100, 120), yticks=())
    inside = 0
    order = sorted(LIQUIDS, key=lambda q: q[2] / q[1])
    for k, (name, T, q) in enumerate(order):
        y = 11 - k
        v = 1000 * q / T
        band = 72 <= v <= 87.1
        inside += band
        col = ENTROPY if band else STOCK if v < 72 else MATTER
        c.segment(tuple(f(0, y)), tuple(f(v, y)), color=tint(col, 0.6), width=1.0)
        dot(c, f(v, y), col, 0.1)
        words(c, *(f(0, y) + (-0.15, 0)), name, pos="left", size="footnotesize")
        words(c, *(f(v, y) + (0.2, 0)), f"{v:.0f}", col, pos="right", size="footnotesize")
    assert inside == 7
    words(c, *f(105, 6.2), "hydrogen bonds", MATTER)
    words(c, *f(47, 11.0), "too near to zero", STOCK)
    words(c, 7.75, 0.35, "entropy of boiling in J/(mol K)")

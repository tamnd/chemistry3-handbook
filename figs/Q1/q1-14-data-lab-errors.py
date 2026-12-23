"""Q1, Chapter 14, fig:mis-data-lab-errors. What is missing in the bonds of eight molecules, by one determinant and by coupled clusters."""

from _q1_14 import BETTER, FULL, GREY, INK, bar, bonds, frame, hatched, name, number, page, text

from chb.figlib import figure

H = 2.9
PAIRS = {"H2": 1, "HCl": 1, "Cl2": 1, "HF": 1, "F2": 1, "CO": 2, "O2": 1, "N2": 3}


@figure("q1-14-data-lab-errors", size=(FULL, H), kind="graph",
        alt="Eight pairs of bars, the part of the measured bond that is missing in the calculation, in electronvolts. One determinant misses between 1 and 5, most for nitrogen and oxygen. Coupled clusters miss about one half for nitrogen and less for the others.")
def errors(c):
    page(c, FULL, H)
    f = frame(c, (0, 8), (0, 5.4), (1.0, 1.35, 13.2, 6.1))
    f.axes("", "", xticks=(), yticks=range(6), over=(0.05, 0.2))
    b = bonds()
    for i, (m, n) in enumerate(PAIRS.items()):
        one, cc, true = b[m]["depth"]
        for x, v, k in ((i + 0.3, true - one, 0), (i + 0.7, true - cc, 1)):
            p, q = f(x, 0), f(x, v)
            (hatched if k == 0 else bar)(c, *p, 0.52, q[1] - p[1], *(() if k == 0 else (BETTER, 0.45)))
            text(c, *q, number(v + 1e-6) if v > 0.1 else number(v, 2), INK, "above", gap=2)
        text(c, *f(i + 0.5, 0), name(m), INK, "below", gap=5, size="small")
        text(c, f(i + 0.5, 0)[0], 0.45, str(n), INK)
    text(c, 0.95, 0.45, "pairs", INK, "left", gap=0)
    text(c, 0.2, 6.75, "missing in the bond, in eV", INK, "right", gap=0)
    hatched(c, 5.9, 6.6, 0.4, 0.28, step=0.1)
    text(c, 6.2, 6.75, "one determinant", INK, "right", gap=0)
    bar(c, 9.6, 6.6, 0.4, 0.28, BETTER, 0.45)
    text(c, 9.9, 6.75, "coupled clusters", INK, "right", gap=0)

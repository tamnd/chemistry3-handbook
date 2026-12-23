"""Q1, Chapter 13, fig:scf-atoms. One determinant for ten atoms: the share of the measured energy and what is missing in eV."""
from _q1_13 import EV, FULL, KINETIC, ONE, bar, frame, page, rows

from chb.figlib import figure

SHARE = (100, 98.56, 99.40, 99.35, 99.49, 99.57, 99.62, 99.61, 99.61, 99.61)
MISSING = (0, 1.14, 1.23, 2.60, 3.40, 4.41, 5.64, 7.92, 10.64, 13.76)


@figure("q1-13-atoms-from-the-method", size=(FULL, 3.1), kind="graph",
        alt="Two graphs above each other for the atoms from hydrogen to neon. Upper graph, the share of the measured energy: 100 percent for hydrogen, 98.6 for helium, 99.4 for lithium and beryllium, then 99.5 to 99.6. "
            "Lower graph, bars for what is missing in eV: 0 for hydrogen, 1.1, 1.2, 2.6, 3.4, 4.4, 5.6, 7.9, 10.6, and 13.8 for neon.")
def atoms(c):
    page(c, FULL, 3.1)
    data = rows("atoms.csv")
    f = frame(c, (0.4, 10.6), (98, 100.2), (1.5, 4.75, 13.0, 7.1))
    g = frame(c, (0.4, 10.6), (0, 15), (1.5, 0.95, 13.0, 3.55))
    names = [r["atom"] for r in data]
    f.axes("", "", xticks=(), yticks=(98, 99, 100), over=0.15)
    g.axes("", "", xticks=range(1, 11), xticklabels=names, yticks=(0, 5, 10), over=0.15)
    pts = []
    for i, r in enumerate(data):
        one, true = float(r["one_determinant_hartree"]), float(r["measured_hartree"])
        share, miss = 100 * one / true, (one - true) * EV
        assert abs(share - SHARE[i]) < 0.06 and abs(miss - MISSING[i]) < 0.011
        pts.append(f(i + 1, share))
        a, b = g(i + 0.72, 0), g(i + 1.28, max(miss, 0))
        if miss > 0.5:
            bar(c, *a, *b, KINETIC, k=0.5)
        c.text(g(i + 1, max(miss, 0)), f"{max(miss, 0):.1f}", pos="above", gap=2, size="footnotesize", tick=True)
    c.path(pts, color=ONE, width=1.4)
    for i in range(10):
        f.point(i + 1, float(data[i]["one_determinant_hartree"]) / float(data[i]["measured_hartree"]) * 100, color=ONE, r=2.6)
    c.text((0.1, 7.55), "share of the measured energy, in percent", pos="right", gap=0, color=ONE)
    c.text((0.1, 4.0), "what is missing, in eV", pos="right", gap=0, color=KINETIC)

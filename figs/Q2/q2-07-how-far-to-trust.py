"""Q2, Chapter 7, fig:cnf-trust. The errors of MMFF94 and GFN2-xTB for fifteen gaps of butane, pentane and hexane. Data: data/Q2/butane-turn, gaps.csv; the reference is from GMTKN55."""
from _q2_07 import FIELD, FULL, GREY, INK, XTB, computed, dashes, data, figure, graph, page, words


@figure("q2-07-how-far-to-trust", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph of errors from minus 2 to plus 11 kJ/mol for fifteen shapes. For the nine shapes without a bump the orange squares lie between 0.4 and 3.3 and the teal circles between minus 0.4 and 2.1. For the six shapes with a bump the squares rise from 4.1 to 10.3, and the circles lie between minus 1.8 and minus 0.1.")
def trust(c):
    page(c, FULL, 3.1)
    rows = [(float(r["reference_kJ_mol"]), float(r["MMFF94_kJ_mol"]), float(r["GFN2_kJ_mol"]), "x" in r["shape"].lower()) for r in data("butane-turn", "gaps")]
    rows.sort(key=lambda r: (r[3], r[0]))
    assert sum(r[3] for r in rows) == 6 and len(rows) == 15
    f = graph(c, (1.0, 0.95, 12.9, 6.95), (0, 16.4), (-3, 11), [], range(-2, 12, 2), "", "error, kJ/mol")
    c.segment(f(0, 0), f(16.4, 0), color=INK, width=1.1)
    x = [i + 1 + (0.6 if r[3] else 0) for i, r in enumerate(rows)]
    dashes(c, f(9.8, -3), f(9.8, 11))
    computed(c, [f(a, r[1] - r[0]) for a, r in zip(x, rows)], color=FIELD, r=0.1, square=True)
    computed(c, [f(a, r[2] - r[0]) for a, r in zip(x, rows)], color=XTB, r=0.1)
    words(c, *f(5, -3.9), "nine shapes without a bump", color=GREY)
    words(c, *f(13, -3.9), "six with a bump", color=GREY)
    words(c, *f(6.6, 5.0), "MMFF94", color=FIELD)
    words(c, *f(13.1, -2.4), "GFN2-xTB", color=XTB)

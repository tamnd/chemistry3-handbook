"""A1, Chapter 7, fig:edt-same-cliff. The curve of an acid and the curve of a metal, with the place where the constant can be read."""

from _a1_05 import ETHANOIC, FLASK, ph_at
from _a1_07 import ANALYTE, EDGE, K10, STRUT, TITRANT, dot, draw, graph, page, pm

from chb.figlib import FULL, figure

XS = sorted({k / 50 for k in range(1, 111)} | {1 + k / 1000 for k in range(-40, 41)})
PKA = ETHANOIC[0]
assert abs(ph_at(12.5, FLASK) - PKA) < 0.01 and abs(pm(25.0, K10) - K10) < 0.01


@figure("a1-07-same-cliff-as-acid", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two curves against the volume, counted in ends. Acetic acid with a strong base has its mark at one half of the end, where pH is 4.76. Calcium with EDTA has its mark at twice the end, where pCa is 10.25. Both have the cliff at 1.")
def same(c):
    page(c, FULL, 2.6)
    for x0, yr, yt, name, f_, at, words, side in (
            (0.75, (2, 13), range(2, 14, 2), "pH, acetic acid", lambda x: ph_at(25 * x, FLASK), 0.5, "p$K_\\mathrm{a}$", -1),
            (7.6, (2, 13), range(2, 14, 2), "pCa, calcium", lambda x: pm(12.5 * x, K10), 2.0, "$\\log_{10} K'$", 1)):
        f = graph(c, (0, 2.2), yr, (x0, 1.1, x0 + 5.5, 5.5), (0, 0.5, 1, 1.5, 2), yt, x="volume, in times of the end", y=name, xl=["0", "0.5", "1", "1.5", "2"])
        c.segment(f(1, 2), f(1, 13), color=EDGE, width=1.0, dash="dashed")
        draw(c, f, [(x, f_(x)) for x in XS], ANALYTE, 2.4)
        q = f(at, f_(at))
        c.segment(f(at, 2), q, color=TITRANT, width=1.0, dash="dotted")
        dot(c, q, TITRANT, 0.12)
        c.text((q[0], q[1] + 0.45), STRUT + words, color=TITRANT)

"""A1, Chapter 5, fig:abt-unknown. The curve of a powder without a label: 50.0 mL and base of 0.1000 mol/L."""

from _a1_05 import ANALYTE, dot, draw, graph, page, ph_at, volume, way

from chb.figlib import FULL, figure

ACID = [((4.202,), 0.040)]
VS = (0, 5, 10, 15, 19, 19.9, 20, 20.1, 21, 25)
assert [f"{ph_at(v, ACID, v0=50):.2f}" for v in VS] == ["2.81", "3.74", "4.21", "4.68", "5.48", "6.50", "8.33", "10.15", "11.15", "11.82"], [ph_at(v, ACID, v0=50) for v in VS]


@figure("a1-05-problem-unknown-acid", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A titration curve from pH 2.8 at 0 mL through pH 4.2 at 10 mL to a cliff at 20 mL and pH 11.8 at 25 mL, with a fine grid for reading.")
def unknown(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 26), (0, 14), (1.2, 1.15, 13.0, 6.85), range(0, 27, 2), range(0, 15, 1))
    draw(c, f, way(lambda p: volume(p, ACID, v0=50), 0, 26), ANALYTE, 2.0)
    for v in VS:
        dot(c, f(v, ph_at(v, ACID, v0=50)), ANALYTE, 0.09)

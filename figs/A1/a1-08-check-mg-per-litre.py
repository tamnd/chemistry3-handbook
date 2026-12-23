"""A1, Chapter 8, fig:rdx-check-mg. From the volume of thiosulfate to the oxygen, 200 mL of water and 0.0250 mol/L."""

from _a1_08 import ANALYTE, STRUT, TITRANT, graph, page

from chb.figlib import FULL, figure

H = 2.9
SLOPE = 0.0250 / 4 * 32.00 / 0.200                                 # mg/L for a millilitre
assert abs(SLOPE - 1) < 1e-12
A, B, D = 6.2, 3.4, 11.5


@figure("a1-08-check-mg-per-litre", size=(FULL, H), aspect="auto", kind="graph",
        alt="A straight line through zero of the oxygen against the volume of thiosulfate, from 0 to 12 millilitres. Bottle A, bottle B and bottle D have a "
            "mark on the line. A note says that bottle C had 100 millilitres of water and took 3.6 millilitres.")
def check(c):
    page(c, FULL, H)
    f = graph(c, (0, 12.6), (0, 12.6), (1.2, 1.15, 9.3, 6.4), "thiosulfate, mL", "oxygen, mg/L", range(0, 13), range(0, 13, 2))
    for k in range(1, 12, 2):
        c.segment(f(0, k), f(12.6, k), color="light", width=0.5, layer=0)
    c.segment(f(0, 0), f(12.5, 12.5), color="ink", width=1.8)
    for v, name in ((A, "A"), (B, "B"), (D, "D")):
        c.path([f(v, 0), f(v, v), f(0, v)], color=ANALYTE, width=0.9, dash="dashed")
        c.circle(f(v, v), 0.1, n=24, fill=ANALYTE, color="white", width=0.7)
        c.text(f(v, v), STRUT + name, pos="above left", color=ANALYTE, gap=4)
    for k, (t, col) in enumerate((("bottle C", TITRANT), ("100 mL of water", "ink"), ("took 3.6 mL", "ink"))):
        c.text((9.85, 4.9 - 0.5 * k), STRUT + t, pos="right", color=col)
    c.rounded_rect(9.7, 3.5, 13.2, 5.3, 0.12, color=TITRANT, width=0.9)

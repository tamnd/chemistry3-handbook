"""A1, Chapter 5, fig:abt-carbonate-steps. Sodium carbonate with hydrochloric acid, all the gas kept in the flask."""

from _a1_05 import ANALYTE, CARBONIC, STRUT, TITRANT, acid_volume, dot, draw, graph, page, ph_acid, way

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SODA = [(CARBONIC, 0.05)]
assert [f"{ph_acid(v, SODA, 0.1):.2f}" for v in (0, 6.25, 12.5, 18.75, 24.8, 25, 25.2)] == ["11.50", "10.32", "8.34", "6.35", "4.59", "3.98", "3.37"]


@figure("a1-05-two-carbonate-steps", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A falling curve from pH 11.5 with a low step at 12.5 mL and pH 8.3 and a second step at 25 mL and pH 4.0. A strip under the curve names the partners: carbonate and hydrogencarbonate up to "
            "12.5 mL, hydrogencarbonate and carbon dioxide up to 25 mL, then extra acid.")
def steps(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 6.85), range(0, 41, 5), range(0, 15, 2), x="volume of acid in mL")
    for v, p, words in ((12.5, 8.34, "first end"), (25, 3.98, "second end")):
        c.segment(f(v, 0), f(v, p), color=TITRANT, width=1.0, dash="dashed")
    draw(c, f, way(lambda p: acid_volume(p, SODA, 0.1), 0, 40), ANALYTE, 2.4)
    dot(c, f(12.5, 8.34), TITRANT, 0.13)
    dot(c, f(25, 3.98), TITRANT, 0.13)
    c.text(f(13, 9.1), STRUT + "one proton for each carbonate", pos="right", color=TITRANT)
    c.text(f(25.8, 4.7), STRUT + "two protons for each", pos="right", color=TITRANT)
    for x, tex in ((6.25, (r"CO3^2-", "HCO3-")), (18.75, ("HCO3-", "CO2"))):
        c.label(f(x, 1.15), ch.tex(tex[0]) + r"\;\text{and}\;" + ch.tex(tex[1]), pos="center", gap=0)
    c.label(f(32.5, 0.85), r"\text{extra}\;" + ch.tex("H3O+"), pos="center", gap=0)

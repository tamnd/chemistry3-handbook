"""A1, Chapter 5, fig:abt-sideways. The volume of base against the pH, with the mean charge on the right."""

from _a1_05 import ANALYTE, ETHANOIC, FLASK, PRODUCT, STRUT, draw, graph, mean_charge, page, volume

from chb.figlib import FULL, figure

PHS = [2.88 + 9.4 * i / 400 for i in range(401)]


@figure("a1-05-volume-against-ph", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The volume of base from 0 to 35 mL against the pH from 2 to 13. The blue curve climbs from 0 to 25 mL between pH 3 and 7, is flat until pH 10, and then "
            "climbs steeply. A dashed green curve, 25 mL times the mean charge, lies on it up to pH 10 and then stays flat.")
def sideways(c):
    page(c, FULL, 2.7)
    f = graph(c, (2, 13), (0, 35), (1.2, 1.15, 12.9, 5.8), range(2, 14), range(0, 36, 5), x="pH", y="volume of base in mL")
    draw(c, f, [(p, volume(p, FLASK)) for p in PHS if volume(p, FLASK) <= 35], ANALYTE, 2.6)
    draw(c, f, [(p, 25 * mean_charge(ETHANOIC, p)) for p in (2 + 11 * i / 300 for i in range(301))], PRODUCT, 1.5, "dashed")
    c.text(f(7.4, 22.6), STRUT + r"dashed: 25 mL times the mean charge $\bar{z}$", pos="right", color=PRODUCT)
    c.text(f(11.8, 30), STRUT + "the equation", pos="left", color=ANALYTE)

"""A1, Chapter 5, fig:abt-gas. The next hydroxide ion in a flask with dissolved carbon dioxide and in one without."""

from _a1_05 import ANALYTE, GREY, MATRIX, STRUT, TITRANT, flask, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ch.conserved({"CO2": 1, "OH-": 1}, {"HCO3-": 1})
ch.conserved({"CH3COOH": 1, "OH-": 1}, {"CH3COO-": 1, "H2O": 1})


def ball(c, x, y, tex, colour, r=0.42):
    c.circle((x, y), r, n=40, fill=tint(colour, 0.8), color=colour, width=1.0)
    c.label((x, y), ch.tex(tex), pos="center", size="footnotesize", gap=0, color=colour)


@figure("a1-05-gas-stays-and-goes", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="Two open flasks. In the left one four molecules of carbon dioxide are in the liquid, and an arrow goes from the hydroxide ion to one of them. In the right one the carbon dioxide leaves through the neck, "
            "and the arrow goes from the hydroxide ion to the last molecule of ethanoic acid.")
def gas(c):
    page(c, FULL, 3.0)
    for x, words in ((3.3, "the gas stays and takes the hydroxide"), (10.1, "the gas has gone, the acid takes it")):
        flask(c, x, 0.95, 5.6, tint(MATRIX, 0.86), 0.5)
        c.text((x, 0.45), STRUT + words)
    for x, y in ((2.0, 1.75), (2.75, 3.05), (3.3, 1.65)):
        ball(c, x, y, "CO2", GREY)
    ball(c, 4.6, 1.75, "CO2", GREY)
    ball(c, 4.0, 3.0, "OH-", TITRANT)
    c.arrow((4.2, 2.6), (4.42, 2.17), width=1.3, color=TITRANT)
    for x, y in ((9.0, 1.6), (9.55, 2.5)):
        c.rounded_rect(x - 0.82, y - 0.3, x + 0.82, y + 0.3, 0.28, fill="white", color=ANALYTE, width=1.0)
        c.label((x, y), ch.tex("CH3COO-"), pos="center", size="footnotesize", gap=0, color=ANALYTE)
    c.rounded_rect(10.17, 1.3, 11.93, 1.9, 0.28, fill=tint(ANALYTE, 0.7), color=ANALYTE, width=1.0)
    c.label((11.05, 1.6), ch.tex("CH3COOH"), pos="center", size="footnotesize", gap=0, color=ANALYTE)
    ball(c, 10.9, 3.1, "OH-", TITRANT)
    c.arrow((10.95, 2.62), (11.03, 2.0), width=1.3, color=TITRANT)
    for x, y in ((10.02, 4.85), (10.2, 5.8), (9.9, 7.05)):
        ball(c, x, y, "CO2", GREY, 0.36)
    c.arrow((11.3, 5.7), (11.3, 6.9), width=1.3, color=GREY)

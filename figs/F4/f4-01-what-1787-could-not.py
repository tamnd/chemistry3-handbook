"""F4, Chapter 1, fig:nam-limits. Four names of 1787 beside what we know today: where the plan had to stop, and where it slipped."""

from _f4_names import COUNT, MINUS, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ROWS = (("sucre", "sucre", "C12H22O11", "the parts were not known", COUNT), ("camphre", "camphre", "C10H16O", "the parts were not known", COUNT),
        ("esprit de sel", "acide muriatique", "HCl", "there is no oxygen in it", MINUS))


@figure("f4-01-what-1787-could-not", size=(FULL, 2.05), aspect="auto", kind="map",
        alt="A table with three rows. Sucre stays sucre in 1787; today C12H22O11; the parts were not known. Camphre stays camphre; "
            "today C10H16O; the parts were not known. Esprit de sel becomes acide muriatique; today HCl in water; there is no "
            "oxygen inside, against the idea of 1787.")
def what_1787_could_not(c):
    page(c, FULL, 2.05)
    for x, words in ((1.35, "before"), (4.45, "1787"), (7.3, "today"), (11.0, "what went wrong")):
        c.text((x, 4.85), STRUT + words, color="mutedtext")
    for k, (old, new, formula, why, colour) in enumerate(ROWS):
        y = 3.75 - 1.35 * k
        c.rounded_rect(0.1, y - 0.52, 13.36, y + 0.52, 0.08, color=colour, width=0.7, fill=tint(colour, 0.92))
        c.text((1.35, y), STRUT + r"\textit{" + old + "}")
        c.arrow((2.6, y), (3.0, y), color="muted")
        c.text((4.45, y), STRUT + r"\textit{" + new + "}")
        c.label((7.3, y), ch.tex(formula, ""), pos="center")
        c.text((11.0, y), STRUT + why, color=colour)

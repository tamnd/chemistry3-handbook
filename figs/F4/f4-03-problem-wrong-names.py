"""F4, Chapter 3, fig:sal-problem-bottles. Six bottles with a formula and a name. Three of the names are wrong."""

from _f4_tags import COUNT, MARK, PLUS, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BOTTLES = (("CaCl2", "calcium", "dichloride", PLUS), ("FeCl3", "iron(III)", "chloride", COUNT), ("Na2SO4", "sodium", "sulfite", MARK),
           ("CuO", "copper(II)", "oxide", PLUS), ("Fe2O3", "iron(II)", "oxide", COUNT), ("NH4Cl", "ammonium", "chloride", MARK))


@figure("f4-03-problem-wrong-names", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six bottles with numbers from 1 to 6. 1: CaCl2, calcium dichloride. 2: FeCl3, iron(III) chloride. 3: Na2SO4, "
            "sodium sulfite. 4: CuO, copper(II) oxide. 5: Fe2O3, iron(II) oxide. 6: NH4Cl, ammonium chloride.")
def problem_wrong_names(c):
    page(c, FULL, 1.75)
    for k, (formula, first, second, colour) in enumerate(BOTTLES):
        x, w = 0.12 + 2.24 * k, 2.05
        c.rounded_rect(x, 0.6, x + w, 3.3, 0.2, fill=tint(colour, 0.78), width=1.0)
        c.polygon([(x + 0.55, 3.3), (x + w - 0.55, 3.3), (x + w - 0.55, 3.5), (x + 0.55, 3.5)], fill=tint(colour, 0.78), width=0.8)
        c.rounded_rect(x + 0.42, 3.5, x + w - 0.42, 4.0, 0.07, fill="white", width=1.0)
        c.polygon([(x + 0.03, 0.95), (x + w - 0.03, 0.95), (x + w - 0.03, 2.95), (x + 0.03, 2.95)], fill="white", width=0.7)
        c.label((x + w / 2, 2.5), ch.tex(formula), pos="center")
        c.text((x + w / 2, 1.8), r"\strut " + first)
        c.text((x + w / 2, 1.34), r"\strut " + second)
        c.text((x + w / 2, 0.28), rf"\strut \textbf{{{k + 1}}}", color="muted")

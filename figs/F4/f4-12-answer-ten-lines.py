"""F4, Chapter 12, fig:smi-answer-lines. The drawings that belong to the ten lines of the first problem."""

from _f4_12_problems import TEN, drawn, molecules, page, skeleton

from chb.figlib import FULL, figure

RECORD = {"g": molecules.structure("structures/salicylic-acid.yaml"), "i": molecules.structure("structures/benzyl-alcohol.yaml")}
WIDE = (2.7, 2.9, 2.3, 2.5, 2.8, 2.8, 2.3, 2.9, 2.5, 2.8)


@figure("f4-12-answer-ten-lines", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Ten skeletal formulas: propan-1-ol, 2-methylpropane, butanone, glycine, cyclopentane, malic acid, salicylic acid, the ester of 3-methylbutan-1-ol and acetic acid, benzyl alcohol, "
            "and L-lactic acid with a wedge.")
def ten(c):
    page(c, FULL, 2.6)
    for row in (0, 1):
        x, y = 0.0, 5.05 - 3.3 * row
        for (key, (words, angles, formula, name)), w in list(zip(TEN.items(), WIDE, strict=True))[5 * row:5 * row + 5]:
            mol = RECORD[key] if angles is None else drawn(words, angles)
            assert mol.formula == formula
            skeleton(c, mol, (x + w / 2, y), 0.46 if key != "h" else 0.42)
            c.text((x + w / 2, y - 1.15), rf"\strut ({key}) {name}", color="mutedtext", size="small")
            if key == "h":
                c.text((x + w / 2, y - 1.5), r"\strut ethanoate", color="mutedtext", size="small")
            x += w

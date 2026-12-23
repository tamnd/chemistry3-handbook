"""E1, Chapter 4, fig:sun-three. Three filter molecules, with the part marked that catches the light."""

from _e1_04 import AVO, OCR, OMC, lines, page, say

from chb.figlib import FULL, figure, molecules

A, B, C = (molecules.structure(f) for f in ("structures/avobenzone-enol.yaml", "structures/octinoxate.yaml", "structures/octocrylene.yaml"))
assert (A.formula, B.formula, C.formula) == ("C20H22O3", "C18H26O3", "C24H27NO2")


def lit(mol):
    """The atoms at a double or a triple bond, counted from 1."""
    return tuple(sorted({k + 1 for b in mol.bonds if b.order > 1 for k in (b.a, b.b)}))


@figure("e1-04-three-filters", size=(FULL, 3.5), kind="structure",
        alt="The skeletal formulas of avobenzone, octinoxate and octocrylene. In each one the atoms at the row of double bonds are marked: two rings and a bridge in avobenzone, one ring and a "
            "short bridge in octinoxate, two rings and a bridge in octocrylene. The rest is a chain or a branched end that takes no light.")
def three(c):
    page(c, FULL, 3.5)
    b = 0.56
    for mol, x, y in ((A, 3.4, 6.7), (B, 10.1, 6.75), (C, 3.3, 2.45)):
        xs, ys = zip(*mol.xy, strict=True)
        molecules.skeletal(c, mol, at=(x + b * (mol.xy[0][0] - 0.5 * (min(xs) + max(xs))), y + b * (mol.xy[0][1] - 0.5 * (min(ys) + max(ys)))), bond=b, highlight=lit(mol))
    say(c, 3.4, 5.15, "avobenzone, for UVA", AVO)
    say(c, 10.1, 5.0, "octinoxate, for UVB", OMC)
    say(c, 3.3, 0.3, "octocrylene, for UVB", OCR)
    lines(c, 7.2, 3.4, ("In colour: the row where double and", "single bonds change places. It", "catches the light."), pos="right")
    lines(c, 7.2, 1.7, ("In black: the rest. It takes no light", "that the sun sends us, and it keeps", "the molecule in the oil."), pos="right")

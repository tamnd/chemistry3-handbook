"""F4, Chapter 11, fig:han-problem-ez. Six double bonds without letters, for a problem."""

from _f4_11 import double, page

from chb.figlib import FULL, figure

COLOURS = "real"
SIX = {"A": (("CH3", "H"), ("CH2CH3", "H"), "Z"), "B": (("Cl", "CH3"), ("H", "CHO"), "E"), "C": (("CH3", "CH3"), ("H", "COOH"), None),
       "D": (("CH2OH", "CHO"), ("CH2CH3", "CH(CH3)2"), "Z"), "E": (("CH2Cl", "OCH3"), ("F", "CH2Cl"), "E"),
       "F": (("CH2SH", "COOH"), ("H", "CH3"), "E")}


@figure("f4-11-problem-ez", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Six double bonds with the names A to F. Left end above and below, then right end above and below: A CH3, H, CH2CH3, H; B Cl, CH3, H, "
            "CHO; C CH3, CH3, H, COOH; D CH2OH, CHO, CH2CH3, CH(CH3)2; E CH2Cl, OCH3, F, CH2Cl; F CH2SH, COOH, H, CH3.")
def problem_ez(c):
    page(c, FULL, 2.5)
    for k, (name, (left, right, want)) in enumerate(SIX.items()):
        x, y = 2.15 + 4.45 * (k % 3), 4.85 - 3.1 * (k // 3)
        double(c, (x, y), left, right, want, ranks=False)
        c.text((x - 1.9, y), rf"\textbf{{{name}}}")

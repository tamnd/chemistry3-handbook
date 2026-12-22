"""F4, Chapter 11, fig:han-six. Six wedge drawings without letters, for a check question."""

from _f4_11 import centre, drawn, page

from chb.figlib import FULL, figure

COLOURS = "real"
SIX = {"A": ({"Br": (90, "-"), "Cl": (330, "-"), "F": (232, "w"), "H": (188, "h")}, "R"),
       "B": ({"COOH": (90, "-"), "CH3": (330, "-"), "OH": (232, "w"), "H": (188, "h")}, "R"),
       "C": ({"CH2CH3": (30, "-"), "CH3": (150, "-"), "OH": (242, "h"), "H": (298, "w")}, "R"),
       "D": ({"H": (90, "-"), "CHO": (330, "-"), "OH": (232, "h"), "CH2OH": (188, "w")}, "S"),
       "E": ({"NH2": (90, "-"), "CH2Cl": (330, "-"), "H": (232, "w"), "CH3": (188, "h")}, "S"),
       "F": ({"Br": (90, "-"), "CH(CH3)2": (330, "-"), "CH2CH3": (232, "h"), "CH3": (188, "w")}, "S")}


@figure("f4-11-six-centres", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Six wedge drawings with the names A to F. A has Br, Cl, F and H. B has COOH, CH3, OH and H. C has CH2CH3, CH3, OH and H. D has H, "
            "CHO, OH and CH2OH. E has NH2, CH2Cl, CH3 and H. F has Br, CH(CH3)2, CH2CH3 and CH3.")
def six_centres(c):
    page(c, FULL, 2.6)
    for k, (name, (g, want)) in enumerate(SIX.items()):
        x, y = 2.35 + 4.45 * (k % 3), 4.75 - 3.05 * (k // 3)
        assert drawn(g) == want, (name, drawn(g))
        centre(c, (x, y), g, size=1.0, ranks=False)
        c.text((x - 1.75, y + 1.0), rf"\textbf{{{name}}}")

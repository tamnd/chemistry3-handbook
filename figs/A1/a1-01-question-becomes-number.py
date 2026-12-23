"""A1, Chapter 1, fig:qst-question. Three questions from daily life, with the four words of a laboratory."""

from _a1 import ANALYTE, page, tint
from _a1_01 import STRUT

from chb.figlib import FULL, figure

ROWS = ((("``Is this maize", "safe?''"), ("aflatoxin",), ("the ship, as", "the maize lies"), ("$20\\ \\mu$g/kg",), ("unload it,", "or send it back")),
        (("``Are these tablets", "right?''"), ("the active", "substance"), ("one tablet",), ("under 475 mg,", "over 525 mg"), ("sell the box,", "or destroy it")),
        (("``May I water", "my beans?''"), ("table salt",), ("the well,", "in August"), ("1 g/L",), ("water, or wait", "for rain")))
XS = (0.1, 3.05, 5.35, 7.95, 10.55, 13.36)
assert abs(500 * 0.95 - 475) < 1e-9 and abs(500 * 1.05 - 525) < 1e-9


@figure("a1-01-question-becomes-number", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="A table of three questions. Is this maize safe: aflatoxin, in the ship, 20 micrograms in a kilogram, unload it or send it back. Are these "
            "tablets right: the active substance, in one tablet, 475 to 525 milligrams, sell the box or destroy it. May I water my beans: table salt, in the "
            "well in August, 1 gram in a litre, water or wait for rain.")
def table(c):
    page(c, FULL, 2.25)
    top = 5.1
    for a, b, t in zip(XS[1:], XS[2:], ("What?", "In what?", "How much?", "And then?"), strict=False):
        c.polygon([(a + 0.04, top - 0.1), (b - 0.04, top - 0.1), (b - 0.04, top + 0.5), (a + 0.04, top + 0.5)], fill=tint(ANALYTE, 0.82), color=None)
        c.text(((a + b) / 2, top + 0.2), STRUT + t, color=ANALYTE)
    c.text(((XS[0] + XS[1]) / 2, top + 0.2), STRUT + "somebody asks", color="mutedtext")
    for i, row in enumerate(ROWS):
        y = top - 0.95 - 1.55 * i
        c.segment((0.1, y - 0.77), (13.36, y - 0.77), color="light", width=0.6)
        for k, cell in enumerate(row):
            for j, t in enumerate(cell):
                c.text(((XS[k] + XS[k + 1]) / 2, y + 0.45 * ((len(cell) - 1) / 2 - j)), STRUT + t)

"""I2, Chapter 9, fig:hsb-ten. Ten metals with the halides of the table. The moving figure is interactive/ten-metals."""

from _i2_09 import FIRST, GREY, HARD, MIDDLE, SOFT, STRUT, halides, page, row

from chb.figlib import FULL, figure

TEN = ("Cr3+", "Fe3+", "Mn2+", "Cu2+", "Ni2+", "Zn2+", "Pb2+", "Cd2+", "Ag+", "Hg2+")


@figure("i2-09-ten-metals-four-halides", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A graph of log K1 with ten lines for fluoride, chloride, bromide and iodide. Seven lines are grey. Three are strong: iron(III) falls, zinc(II) falls a little, "
            "silver(I) rises.")
def ten(c):
    page(c, FULL, 2.75)
    at = halides(c, 1.0, 0.65, 8.4, 5.75, -6, 14.5)
    strong = {"Fe3+": HARD, "Zn2+": MIDDLE, "Ag+": SOFT}
    assert len(set(TEN)) == 10 and all("F" in FIRST[m] and "Cl" in FIRST[m] for m in TEN)
    for m in TEN:
        if m not in strong:
            row(c, at, m, GREY, 0.9, 0.06)
    for m, hue in strong.items():
        row(c, at, m, hue, 2.0)
    c.text((at("Cl", 0)[0] + 0.25, at("Cl", 1.95)[1] + 0.05), "", gap=0)
    for v, words, hue in ((6.6, "silver(I)", SOFT), (-2.04, "zinc(II)", "#475569")):
        c.text((at("I", v)[0] + 0.25, at("I", v)[1]), STRUT + words, pos="right", gap=0, color=hue)
    c.text((at("F", 6.04)[0], at("F", 6.04)[1] + 0.32), STRUT + "iron(III)", gap=0, color=HARD)
    c.text((9.75, 5.0), STRUT + "grey: seven more", pos="right", gap=0, color="mutedtext")

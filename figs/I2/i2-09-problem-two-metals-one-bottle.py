"""I2, Chapter 9, fig:hsb-bottle. Iron(III), cadmium(II), fluoride and chloride in one bottle, before anything is sorted."""

from _i2_09 import DISC, HALIDE, METAL, STRUT, ball, page, tint

from chb.figlib import FULL, figure

IONS = (("Fe^{3+}", 5.3, 1.05), ("F^-", 7.35, 0.95), ("Cd^{2+}", 7.95, 2.0), ("Cl^-", 5.45, 2.25), ("Cl^-", 6.35, 1.35), ("Fe^{3+}", 6.85, 2.45), ("F^-", 6.05, 3.0), ("Cd^{2+}", 5.2, 3.2),
        ("Cl^-", 7.6, 3.1), ("F^-", 8.3, 1.15))


@figure("i2-09-problem-two-metals-one-bottle", size=(FULL, 2.05), aspect="auto", kind="particles",
        alt="A closed bottle with water. In it two iron(III) ions, two cadmium(II) ions, three fluoride ions and three chloride ions, mixed and apart from each other. The word "
            "poisonous stands beside cadmium.")
def bottle(c):
    page(c, FULL, 2.05)
    wall = [(4.6, 0.45), (8.9, 0.45), (8.9, 3.95), (7.6, 4.45), (7.6, 4.75), (5.9, 4.75), (5.9, 4.45), (4.6, 3.95)]
    c.polygon([(4.6, 0.45), (8.9, 0.45), (8.9, 3.65), (4.6, 3.65)], fill="#E0F2FE", color="#E0F2FE", width=0.5)
    c.path(wall, closed=True, width=1.4)
    c.polygon([(5.8, 4.75), (7.7, 4.75), (7.7, 5.1), (5.8, 5.1)], fill=tint(METAL, 0.5), color=METAL, width=1.0)
    for word, x, y in IONS:
        metal = word[0] in "FC" and word[1] in "ed"
        hue = METAL if metal else HALIDE["F" if word[0] == "F" else "Cl"]
        c.circle((x, y), 0.4 if metal else 0.34, fill=DISC if metal else tint(hue, 0.7), color=hue, width=1.0)
        c.label((x, y), rf"\mathrm{{{word}}}", pos="center", gap=0, size="footnotesize", tick=True)
    c.text((0.3, 3.6), STRUT + "iron(III)", pos="right", gap=0)
    c.text((0.3, 3.05), STRUT + "cadmium(II), poisonous", pos="right", gap=0)
    c.text((9.4, 3.6), STRUT + "fluoride", pos="right", gap=0, color=HALIDE["F"])
    c.text((9.4, 3.05), STRUT + "chloride", pos="right", gap=0, color=HALIDE["Cl"])
    c.text((9.4, 1.3), STRUT + "who goes with whom?", pos="right", gap=0, color="mutedtext")

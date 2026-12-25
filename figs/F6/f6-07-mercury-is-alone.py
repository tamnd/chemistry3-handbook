"""F6, Chapter 7, fig:krl-mercury. Hydrogen in pairs, mercury in single atoms, and the vapour of calomel as the print takes it."""

from _f6_07 import FULL, GREY, INK, SOURCE, box, figure, molecule, page, say


BOXES = (("hydrogen", ("H", "H"), "2", "two atoms of 1"), ("mercury", ("Hg",), "200", "one atom of 200"), ("calomel", ("Hg", "Cl"), "235.5", "200 and 35.5"))
AT = ((0.85, 2.6), (2.6, 2.75), (0.95, 1.65), (2.75, 1.75), (0.8, 0.65), (2.65, 0.75))
assert 200 + 35.5 == 235.5


@figure("f6-07-mercury-is-alone", size=(FULL, 2.2), aspect="auto", kind="particles",
        alt="Three boxes of the same size with six molecules each. Hydrogen: six pairs. Mercury: six single atoms. Calomel: six pairs of "
            "one mercury and one chlorine. Under them: the molecule 2, two atoms of 1; the molecule 200, one atom of 200; the "
            "molecule 235.5, 200 and 35.5.")
def mercury_is_alone(c):
    page(c, FULL, 2.2)
    for k, (name, atoms, weight, words) in enumerate(BOXES):
        x0, y0 = 0.3 + 4.5 * k, 1.95
        box(c, x0, y0, x0 + 3.7, y0 + 3.3, "#F4F9FC", GREY, 1.4)
        for x, y in AT:
            molecule(c, x0 + x, y0 + y, atoms, 0.25, words=True)
        say(c, x0 + 1.85, 1.5, name, color=INK)
        say(c, x0 + 1.85, 1.0, f"one molecule {weight}", color=SOURCE)
        say(c, x0 + 1.85, 0.5, words, color=GREY)

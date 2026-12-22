"""F4, Chapter 13, fig:wor-triangles. The seven codes of plastics, after wikipediarecyclingcodes2026."""

from _f4_world import MARK, STRUT, page, triangle

from chb.figlib import FULL, figure

ROWS = (("1", "PET", "bottles", "for drinks"), ("2", "PE-HD", "milk bottles,", "caps"), ("3", "PVC", "pipes,", "windows"),
        ("4", "PE-LD", "bags", ""), ("5", "PP", "food boxes,", "flower pots"), ("6", "PS", "foam cups,", "toys"), ("7", "O", "all other", "plastics"))


@figure("f4-13-plastic-triangles", size=(FULL, 1.35), aspect="auto", kind="drawing",
        alt="Seven triangles with a digit, letters and a use. 1, PET, bottles for drinks. 2, PE-HD, milk bottles and caps. 3, PVC, pipes and "
            "windows. 4, PE-LD, bags. 5, PP, food boxes and flower pots. 6, PS, foam cups and toys. 7, O, all other plastics.")
def plastic_triangles(c):
    page(c, FULL, 1.35)
    w = 13.46 / 7
    for i, (digit, letters, one, two) in enumerate(ROWS):
        x = w * (i + 0.5)
        triangle(c, x, 2.4, 0.78, digit, letters, MARK)
        c.text((x, 1.05), STRUT + one)
        c.text((x, 0.6), STRUT + two)
